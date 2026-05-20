<a id="profiling-from-the-gui"></a>
# Profiling from the GUI

<a id="profiling-linux-targets-from-the-gui"></a>
## Profiling Linux Targets from the GUI

<a id="connecting-to-the-target-device"></a>
### Connecting to the Target Device

Nsight Systems provides a simple interface to profile on localhost or manage multiple connections to Linux or Windows based devices via SSH. The network connections manager can be launched through the device selection dropdown:

On x86\_64:

> ![Empty device list](https://archive.docs.nvidia.com/nsight-systems/2024.3/_images/device-list-empty-x86.png)

On Tegra:

> ![Empty device list](https://archive.docs.nvidia.com/nsight-systems/2024.3/_images/device-list-empty.png)

The dialog has simple controls that allow adding, removing, and modifying connections:

> ![Network connection](https://archive.docs.nvidia.com/nsight-systems/2024.3/_images/network-connection.png)

**Security notice**: SSH is only used to establish the initial connection to a target device, perform checks, and upload necessary files. The actual profiling commands and data are transferred through a raw, unencrypted socket. Nsight Systems should not be used in a network setup where attacker-in-the-middle attack is possible, or where untrusted parties may have network access to the target device.

While connecting to the target device, you will be prompted to input the user’s password. Please note that if you choose to remember the password, it will be stored in plain text in the configuration file on the host. Stored passwords are bound to the public key fingerprint of the remote device.

The **No authentication** option is useful for devices configured for passwordless login using `root` username. To enable such a configuration, edit the file `/etc/ssh/sshd_config` on the target and specify the following option:

```
PermitRootLogin yes
```

Then set empty password using `passwd` and restart the SSH service with `service ssh restart`.

**Open ports**: The Nsight Systems daemon requires port 22 and port 45555 to be open for listening. You can confirm that these ports are open with the following command:

```
sudo firewall-cmd --list-ports --permanent
sudo firewall-cmd --reload
```

To open a port use the following command, skip `--permanent` option to open only for this session:

```
sudo firewall-cmd --permanent --add-port 45555/tcp
sudo firewall-cmd --reload
```

Likewise, if you are running on a cloud system, you must open port 22 and port 45555 for ingress.

**Kernel Version Number** - To check for the version number of the kernel support of Nsight Systems on a target device, run the following command on the remote device:

```
cat /proc/quadd/version
```

Minimal supported version is 1.82.

Additionally, presence of Netcat command (`nc`) is required on the target device. For example, on Ubuntu this package can be installed using the following command:

```
sudo apt-get install netcat-openbsd
```

<a id="system-wide-profiling-options"></a>
### System-Wide Profiling Options

<a id="target-sampling-options"></a>
### Target Sampling Options

Target sampling behavior is somewhat different for Nsight Systems Workstation Edition and Nsight Systems Embedded Platforms Edition.

<a id="hotkey-trace-start-stop"></a>
### Hotkey Trace Start/Stop

Nsight Systems Workstation Edition can use hotkeys to control profiling. Press the hotkey to start and/or stop a trace session from within the target application’s graphic window. This is useful when tracing games and graphic applications that use fullscreen display. In these scenarios switching to Nsight Systems’ UI would unnecessarily introduce the window manager’s footprint into the trace. To enable the use of Hotkey check the Hotkey checkbox in the project settings page:

> ![Hotkey checkbox](https://archive.docs.nvidia.com/nsight-systems/2024.3/_images/hotkey-checkbox.png)

The default hotkey is F12.

<a id="launching-processes"></a>
### Launching Processes

Nsight Systems can launch new processes for profiling on target devices. Profiler ensures that all environment variables are set correctly to successfully collect trace information

> ![Process: Launch](https://archive.docs.nvidia.com/nsight-systems/2024.3/_images/process-launch.png)

The **Edit arguments…** link will open an editor window, where every command line argument is edited on a separate line. This is convenient when arguments contain spaces or quotes.

<a id="profiling-windows-targets-from-the-gui"></a>
## Profiling Windows Targets from the GUI

Profiling on Windows devices is similar to the profiling on Linux devices. Please refer to the [Profiling Linux Targets from the GUI](#profiling-linux-targets-from-the-gui) section for the detailed documentation and connection information. The major differences on the platforms are listed below:

<a id="remoting-to-a-windows-based-machine"></a>
### Remoting to a Windows Based Machine

To perform remote profiling to a target Windows based machines, [install and configure an OpenSSH Server on the target machine.](https://docs.microsoft.com/en-us/windows-server/administration/openssh/openssh_install_firstuse)

<a id="id1"></a>
### Hotkey Trace Start/Stop

Nsight Systems Workstation Edition can use hotkeys to control profiling. Press the hotkey to start and/or stop a trace session from within the target application’s graphic window. This is useful when tracing games and graphic applications that use fullscreen display. In these scenarios switching to Nsight Systems’ UI would unnecessarily introduce the window manager’s footprint into the trace. To enable the use of Hotkey check the Hotkey checkbox in the project settings page:

> ![Hotkey checkbox](https://archive.docs.nvidia.com/nsight-systems/2024.3/_images/hotkey-checkbox.png)

The default hotkey is F12.

**Changing the Default Hotkey Binding** - A different hotkey binding can be configured by setting the HotKeyIntValue configuration field in the config.ini file.

Set the decimal numeric identifier of the hotkey you would like to use for triggering start/stop from the target app graphics window. The default value is 123 which corresponds to 0x7B, or the F12 key.

Virtual key identifiers are detailed in [MSDN’s Virtual-Key Codes](https://docs.microsoft.com/en-us/windows/win32/inputdev/virtual-key-codes).

Note that you must convert the hexadecimal values detailed in this page to their decimal counterpart before using them in the file. For example, to use the F1 key as a start/stop trace hotkey, use the following settings in the config.ini file:

```
HotKeyIntValue=112
```

<a id="target-sampling-options-on-windows"></a>
### Target Sampling Options on Windows

> ![Target sampling options](https://archive.docs.nvidia.com/nsight-systems/2024.3/_images/target-sampling-options-windows.png)

Nsight Systems can sample one process tree. Sampling here means interrupting each processor periodically. The sampling rate is defined in the project settings and is either 100Hz, 1KHz (default value), 2Khz, 4KHz, or 8KHz.

> ![Thread activity option](https://archive.docs.nvidia.com/nsight-systems/2024.3/_images/collect_thread_activity.png)

On Windows, Nsight Systems can collect thread activity of one process tree. Collecting thread activity means that each thread context switch event is logged and (optionally) a backtrace is collected at the point that the thread is scheduled back for execution. Thread states are displayed on the timeline.

If it was collected, the thread backtrace is displayed when hovering over a region where the thread execution is blocked.

<a id="symbol-locations"></a>
### Symbol Locations

Symbol resolution happens on host, and therefore does not affect performance of profiling on the target.

Press the **Symbol locations…** button to open the **Configure debug symbols location** dialog.

> ![Configure debug symbols location](https://archive.docs.nvidia.com/nsight-systems/2024.3/_images/symbols_location_dialog.png)

Use this dialog to specify:

* Paths of PDB files
* Symbols servers
* The location of the local symbol cache

To use a symbol server:

1. Install **Debugging Tools for Windows**, a part of the [Windows 10 SDK](https://developer.microsoft.com/en-us/windows/downloads/windows-10-sdk).
2. Add the symbol server URL using the **Add Server** button.

   Information about Microsoft’s public symbol server, which enables getting Windows operating system related debug symbols can be found [here](https://docs.microsoft.com/en-us/windows-hardware/drivers/debugger/microsoft-public-symbols).

<a id="system-wide-api-trace-on-windows"></a>
### System Wide API Trace on Windows

On Windows, Nsight Systems can trace certain APIs (currently supported: DX11 and
DX12) in already-running applications, by way of system-wide API trace from the
CLI.

To initiate system-wide API tracing, run the Nsight Systems CLI with the
`--trace` option including one or more of the supported APIs, the
``` --system-wide``option set to ``true ```, and without specifying a target
application. System-wide API tracing may be combined with trace types that are
always system-wide such as `--trace=wddm`.

To trace a target application, it must gain the system focus, the user must
either click on the application window or using Alt+Tab to select it.

For example, to trace multiple DX12 applications with PIX markers and GPU
workload trace as well as WDDM events for the next 20 seconds, run the command:

```
nsys profile --trace=dx12-annotations,wddm --dx12-gpu-workload=individual
--duration=20
```

then click each of the target applications’ windows to give them focus.

<a id="profiling-qnx-targets-from-the-gui"></a>
## Profiling QNX Targets from the GUI

Profiling on QNX devices is similar to the profiling on Linux devices. Please refer to the [Profiling Linux Targets from the GUI](#profiling-linux-targets-from-the-gui) section for the detailed documentation. The major differences on the platforms are listed below:

* Backtrace sampling is not supported. Instead backtraces are collected for long OS runtime libraries calls. Please refer to the [OS Runtime Libraries Trace](https://archive.docs.nvidia.com/nsight-systems/2024.3/UserGuide/topics/os-runtime-trace) section for the detailed documentation.
* CUDA support is limited to CUDA 9.0+
* Filesystem on QNX device might be mounted read-only. In that case Nsight Systems is not able to install target-side binaries, required to run the profiling session. Please make sure that target filesystem is writable before connecting to QNX target. For example, make sure the following command works:

  ```
  echo XX > /xx && ls -l /xx
  ```
