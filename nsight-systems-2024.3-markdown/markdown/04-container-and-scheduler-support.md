<a id="container-and-scheduler-support"></a>
# Container and Scheduler Support

<a id="collecting-data-within-a-container"></a>
## Collecting Data Within a Container

While examples in this section use Docker container semantics, other containers
work much the same.

The following information assumes the reader is knowledgeable regarding Docker
containers. For further information about Docker use in general, see the
[Docker documentation](https://docs.docker.com).

We strongly recommend using the CLI to profile in a container. Best container
practice is to split services across containers when they do not require
colocation. The Nsight Systems GUI is not needed to profile and brings in many
dependencies, so the CLI is recommended. If you wish the GUI can be in a
separate side-car container you use after to view your report. All you need is
a shared folder between the containers. See section on [GUI VNC container](#gui-vnc-container)
for more information.

<a id="enable-docker-collection"></a>
### Enable Docker Collection

When starting the Docker to perform a Nsight Systems collection, additional
steps are required to enable the `perf_event_open` system call. This is
required in order to utilize the Linux kernel’s perf subsystem which provides
sampling information to Nsight Systems.

There are three ways to enable the `perf_event_open` syscall. You can enable
it by using the `--privileged=true` switch, adding `--cap-add=SYS_ADMIN`
switch to your docker run command file, or you can enable it by setting the
seccomp security profile if your system meets the requirements.

Secure computing mode (seccomp) is a feature of the Linux kernel that can be
used to restrict an application’s access. This feature is available only if
the kernel is enabled with seccomp support. To check for seccomp support:

```
$ grep CONFIG_SECCOMP= /boot/config-$(uname -r)
```

The official Docker documentation says:

```
"Seccomp profiles require seccomp 2.2.1 which is not available on Ubuntu
14.04, Debian Wheezy, or Debian Jessie. To use seccomp on these distributions,
you must download the latest static Linux binaries (rather than packages)."
```

Download the default seccomp profile file, default.json, relevant to your Docker
version. If `perf_event_open` is already listed in the file as guarded by
`CAP_SYS_ADMIN`, then remove the `perf_event_open` line. Add the following
lines under “syscalls” and save the resulting file as `default_with_perf.json`.

```
{
    "name": "perf_event_open",
    "action": "SCMP_ACT_ALLOW",
    "args": []
},
```

Then you will be able to use the following switch when starting the Docker to
apply the new seccomp profile.

```
--security-opt seccomp=default_with_perf.json
```

<a id="launch-docker-collection"></a>
### Launch Docker Collection

Here is an example command that has been used to launch a Docker for testing
with Nsight Systems:

```
sudo nvidia-docker run --network=host --security-opt seccomp=default_with_perf.json --rm -ti caffe-demo2 bash
```

There is a known issue where Docker collections terminate prematurely with older
versions of the driver and the CUDA Toolkit. If collection is ending
unexpectedly, please update to the latest versions.

After the Docker has been started, use the Nsight Systems CLI to launch a
collection within the Docker. The resulting file can be imported into the
Nsight Systems host like any other CLI result.

<a id="profiling-services-launched-via-kubernetes"></a>
## Profiling Services Launched via Kubernetes

Nsight Systems now can provide profiling via sidecar injection without need to
modify your containers or k8/helm specs.

> ![workflow graph for nsys profiling Kubernetes](https://archive.docs.nvidia.com/nsight-systems/2024.3/_images/k8.png)

Once the sidecar is enabled, the data collected data can be filtered by namespace or
pod using Kubernetes labels, or within a container process by using
command-line regex.

This functionality is compatible with various cloud service provider’s in-house
managed kubernetes variants including AKS, EKS, GKE, and OKE.

Documentation and download for this sidecar is available at
[NCG Sidecar Injector](https://catalog.ngc.nvidia.com/orgs/nvidia/teams/devtools/helm-charts/devtools-sidecar-injector).

<a id="id2"></a>

<a id="gui-vnc-container"></a>
## GUI VNC container

Nsight Systems provides a build script to build a self isolated Docker container
with the Nsight Systems GUI and VNC server.

You can find the build.py script in the `host-linux-x64/Scripts/VncContainer`
directory (or similar on other architectures) under your Nsight Systems
installation directory. You will need to have
[Docker](https://www.docker.com), and Python 3.5 or later.

**Available Parameters**

| Short Name | Full Name | Description |
| --- | --- | --- |
|  | `--vnc-password` | (optional) Default password for VNC access (at least 6 characters). If it is specified and empty user will be asked during the build. Can be changed when running a container. |
| -aba | `--additional-build-arguments` | (optional) Additional arguments, which will be passed to the `docker build` command. |
| -hd | `--nsys-host-directory` | (optional) The directory with Nsight Systems host binaries (with GUI). |
| -td | `--nsys-target-directory` | (optional, repeatable) The directory with Nsight Systems target binaries (can be specified multiple times). |
|  | `--tigervnc` | (optional) Use TigerVNC instead of x11vnc. |
|  | `--http` | (optional) Install noVNC in the Docker container for HTTP access. |
|  | `--rdp` | (optional) Install xRDP in the Docker for RDP access. |
|  | `--geometry` | (optional) Default VNC server resolution in the format WidthxHeight (default 1920x1080). |
|  | `--build-directory` | (optional) The directory to save temporary files (with the write access for the current user). By default, script or tmp directory will be used. |

**Ports**

These ports can be published from the container to provide access to the Docker
container:

| Port | Purpose | Condition |
| --- | --- | --- |
| TCP 5900 | Port for VNC access |  |
| TCP 80 (optional) | Port for HTTP access to noVNC server | Container is build with `--http` parameter |
| TCP 3389 (optional) | Port for RDP access | Container is build with `--rdp` parameter |

**Volumes**

| Docker folder | Purpose | Description |
| --- | --- | --- |
| /mnt/host | Root path for shared folders | Folder owned by the Docker user (inner content can be accessed from Nsight Systems GUI) |
| /mnt/host/Projects |  | Folder with projects and reports, created by Nsight Systems UI in container |
| /mnt/host/logs | Folder with inner services logs | May be useful to send reports to developers |

**Environment variables**

| Variable Name | Purpose |
| --- | --- |
| VNC\_PASSWORD | Password for VNC access (at least 6 characters) |
| NSYS\_WINDOW\_WIDTH | Width of VNC server display (in pixels) |
| NSYS\_WINDOW\_HEIGHT | Height of VNC server display (in pixels) |

**Examples**

With VNC access on port 5916:

```
sudo docker run -p 5916:5900/tcp -ti nsys-ui-vnc:1.0
```

With VNC access on port 5916 and HTTP access on port 8080:

```
sudo docker run -p 5916:5900/tcp -p 8080:80/tcp -ti nsys-ui-vnc:1.0
```

With VNC access on port 5916, HTTP access on port 8080 and RDP access on port 33890:

```
sudo docker run -p 5916:5900/tcp -p 8080:80/tcp -p 33890:3389/tcp -ti nsys-ui-vnc:1.0
```

With VNC access on port 5916, shared “HOME” folder from the host, VNC server
resolution 3840x2160, and custom VNC password

```
sudo docker run -p 5916:5900/tcp -v $HOME:/mnt/host/home -e NSYS_WINDOW_WIDTH=3840 -e NSYS_WINDOW_HEIGHT=2160 -e VNC_PASSWORD=7654321 -ti nsys-ui-vnc:1.0
```

With VNC access on port 5916, shared “HOME” folder from the host, and the
projects folder to access reports created by Nsight Systems GUI in container

```
sudo docker run -p 5916:5900/tcp -v $HOME:/mnt/host/home -v /opt/NsysProjects:/mnt/host/Projects -ti nsys-ui-vnc:1.0
```

<a id="gui-webrtc-container"></a>
## GUI WebRTC container

Instructions for creating a self-isolated Docker container for accessing Nsight Systems through browser using WebRTC.

**Prerequisites**

* x86\_64 Linux
* [Docker](https://docs.docker.com/engine/install)
* Internet access for downloading Ubuntu packages inside the container.

**Build**

To build the docker container use the follwing command:

```
$ sudo ./build.sh
```

The above command will create a docker image, which can be run using `run.sh`

**Additional docker build arguments**

Additional [Docker Build](https://docs.docker.com/engine/reference/commandline/build) arguments may be passed to the `build.sh`. For example:

```
$ sudo ./build.sh --network=host
```

**Run**

To run the docker container:

```
$ sudo ./run.sh
```

At the end of `run.sh` it will provide you with a URL to connect to the WebRTC client. It will look something like `http://$HOST_IP:8080/`. You can use this address in your browser to access Nsight Systems GUI interface.

**Additional docker run arguments**

Additional [Docker Run](https://docs.docker.com/engine/reference/commandline/run) arguments may be passed to the `run.sh.` These argument can be used to mount host directories with Nsight Systems reports to the docker container. For example:

```
$ sudo ./run.sh -v $HOME:/mnt/host/home -v /myawesomereports:/mnt/host/myawesomereports
```

**Runtime environment variables**

Runtime environment variables can be used to configure runtime parameters.

| Variable | Description | Default Value |
| --- | --- | --- |
| HOST\_IP | IP of the server that will be sent to client. This IP should be accessible from the client side to establish client/server connection. | The IP address of the first available network interface. |
| HTTP\_PORT | TCP port for HTTP access to Nsight Systems user interface. | 8080 |
| MEDIA\_PORT | TCP port that will be used for WebRTC data transmission. | 3478 |
| SCREEN | Resolution of the screen used for rendering. Only 1920x1080, 1280x720, 1152x648, 1024x576, 960x720, 800x600 are currently supported | 1920x1080 |
| CONTAINER\_NAME | Name which will be assigned to a running container. | nvidia-devtools-streamer-nsys |

**Volumes**

List of usefull internal Docker folders:

| Docker folder | Purpose | Description |
| --- | --- | --- |
| /mnt/host/logs | Folder with inner services logs | May be useful to send reports to NVIDIA developer |

**Example**

To run the container on 10.10.10.10 network interface, using 8000 HTTP port, 8888 media port:

```
$ sudo HOST_IP=10.10.10.10 HTTP_PORT=8000 MEDIA_PORT=3479 ./run.sh
```

**Stop**

To stop the docker container the command below can be used:

```
$ sudo ./stop.sh
```

If the CONTAINER\_NAME` environment variable was used to specify the name of a container during its start-up, the same variable should also be used when issuing the command to stop the container.
