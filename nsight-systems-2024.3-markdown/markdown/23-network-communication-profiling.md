<a id="network-communication-profiling"></a>
# Network Communication Profiling

Nsight Systems can be used to profiles several popular network communication protocols. To enable this, please select the **Communication profiling options** dropdown.

![Project settings screen](https://archive.docs.nvidia.com/nsight-systems/2024.3/_images/project-settings-all.png)

Then select the libraries you would like to trace:

![Communication library selection screen](https://archive.docs.nvidia.com/nsight-systems/2024.3/_images/project-settings-communication.png)

The corresponding Nsight Systems CLI `--trace|-t` options are `mpi`,
`oshmem` and `ucx`. For multi-node runs, please refer to section on
**Handling Application Launchers** in the **Profiling From the CLI** topic.

<a id="mpi-api-trace"></a>
## MPI API Trace

Nsight Systems has built-in API trace support for Open MPI and MPICH
based MPI implementations via `--trace=mpi` or by selecting the *MPI* checkbox
under *Network profiling options*. If the auto-detection of the MPI
implementation fails, it is possible to specify
it via `--mpi-impl=[openmpi|mpich]` or the respective checkbox in the GUI.

Nsight Systems will trace a subset of the MPI API, including blocking and
non-blocking point-to-point and collective communications as well as MPI
one-sided communications, file I/O, and pack operations
(see [MPI functions traced](#mpi-functions-traced)).

If you require more control over the list of traced APIs or if you are using a
different MPI implementation, you can use the
[NVTX wrappers for MPI](https://github.com/NVIDIA/cuda-profiler/tree/master/nvtx_pmpi_wrappers)
on GitHub. Choose an NVTX domain name other than “MPI”, since it is filtered out
by Nsight Systems when MPI tracing is not enabled. Use the NVTX-instrumented MPI
wrapper library as follows:

`nsys profile -e LD_PRELOAD=${PATH_TO_YOUR_NVTX_MPI_LIB} --trace=nvtx`

![MPI API trace](https://archive.docs.nvidia.com/nsight-systems/2024.3/_images/mpi-trace.png)

Note

If not all ranks are traced, NSYS\_MPI\_STORE\_TEAMS\_PER\_RANK has to be set to 1.
If communicator tracking is still causing issues, it can be disabled by setting
NSYS\_MPI\_DISABLE\_COMMUNICATOR\_TRACKING=1.

<a id="mpi-communication-parameters"></a>
### MPI Communication Parameters

Nsight Systems can get additional information about MPI communication parameters. Currently, the parameters are only visible in the mouseover tooltips or in the eventlog. This means that the data is only available via the GUI. Future versions of the tool will export this information into the SQLite data files for postrun analysis.

In order to fully interpret MPI communications, data for all ranks associated with a communication operation must be loaded into Nsight Systems.

Here is an example of MPI\_COMM\_WORLD data. This does not require any additional team data, since local rank is the same as global rank.

(Screenshot shows communication parameters for an MPI\_Bcast call on rank 3)

![MPI communication parameter trace](https://archive.docs.nvidia.com/nsight-systems/2024.3/_images/mpi-comparam1.png)

When not all processes that are involved in an MPI communication are loaded into Nsight Systems the following information is available.

* Right-hand screenshot shows a reused communicator handle (last number increased).
* Encoding: MPI\_COMM[\*team size\*]\*global-group-root-rank\*.\*group-ID\*

![MPI communication parameter trace](https://archive.docs.nvidia.com/nsight-systems/2024.3/_images/mpi-comparam2.png)

When all reports are loaded into Nsight Systems:

* World rank is shown in addition to group-local rank “(world rank X)”
* Encoding: MPI\_COMM[\*team size\*]{rank0, rank1, …}
* At most 8 ranks are shown (the numbers represent world ranks, the position in the list is the group-local rank)

![MPI communication parameter trace](https://archive.docs.nvidia.com/nsight-systems/2024.3/_images/mpi-comparam3.png)

<a id="id11"></a>

<a id="mpi-functions-traced"></a>
### MPI functions traced

```
MPI_Init[_thread], MPI_Finalize
MPI_Send, MPI_{B,S,R}send, MPI_Recv, MPI_Mrecv
MPI_Sendrecv[_replace]

MPI_Barrier, MPI_Bcast
MPI_Scatter[v], MPI_Gather[v]
MPI_Allgather[v], MPI_Alltoall[{v,w}]
MPI_Allreduce, MPI_Reduce[_{scatter,scatter_block,local}]
MPI_Scan, MPI_Exscan

MPI_Isend, MPI_I{b,s,r}send, MPI_I[m]recv
MPI_{Send,Bsend,Ssend,Rsend,Recv}_init
MPI_Start[all]
MPI_Ibarrier, MPI_Ibcast
MPI_Iscatter[v], MPI_Igather[v]
MPI_Iallgather[v], MPI_Ialltoall[{v,w}]
MPI_Iallreduce, MPI_Ireduce[{scatter,scatter_block}]
MPI_I[ex]scan
MPI_Wait[{all,any,some}]

MPI_Put, MPI_Rput, MPI_Get, MPI_Rget
MPI_Accumulate, MPI_Raccumulate
MPI_Get_accumulate, MPI_Rget_accumulate
MPI_Fetch_and_op, MPI_Compare_and_swap

MPI_Win_allocate[_shared]
MPI_Win_create[_dynamic]
MPI_Win_{attach, detach}
MPI_Win_free
MPI_Win_fence
MPI_Win_{start, complete, post, wait}
MPI_Win_[un]lock[_all]
MPI_Win_flush[_local][_all]
MPI_Win_sync

MPI_File_{open,close,delete,sync}
MPI_File_{read,write}[_{all,all_begin,all_end}]
MPI_File_{read,write}_at[_{all,all_begin,all_end}]
MPI_File_{read,write}_shared
MPI_File_{read,write}_ordered[_{begin,end}]
MPI_File_i{read,write}[_{all,at,at_all,shared}]
MPI_File_set_{size,view,info}
MPI_File_get_{size,view,info,group,amode}
MPI_File_preallocate

MPI_Pack[_external]
MPI_Unpack[_external]
```

<a id="openshmem-library-trace"></a>
## OpenSHMEM Library Trace

If OpenSHMEM library trace is selected Nsight Systems will trace the subset of OpenSHMEM API functions that are most likely be involved in performance bottlenecks. To keep overhead low Nsight Systems does not trace all functions.

**OpenSHMEM 1.5 Functions Not Traced**

```
shmem_my_pe
shmem_n_pes
shmem_global_exit
shmem_pe_accessible
shmem_addr_accessible
shmem_ctx_{create,destroy,get_team}
shmem_global_exit
shmem_info_get_{version,name}
shmem_{my_pe,n_pes,pe_accessible,ptr}
shmem_query_thread
shmem_team_{create_ctx,destroy}
shmem_team_get_config
shmem_team_{my_pe,n_pes,translate_pe}
shmem_team_split_{2d,strided}
shmem_test*
```

<a id="ucx-api-trace"></a>
## UCX API Trace

If UCX API trace is selected Nsight Systems will trace the subset of functions
of the UCX protocol layer UCP that are most likely be involved in performance
bottlenecks. To keep overhead low Nsight Systems does not trace all functions.

The following environment variables control what is recorded:

* `NSYS_UCP_COMM_SUBMIT`: (enabled by default) If set to `0`, UCP communication
  submission calls are not recorded any more. These calls are usually short,
  because the communication itself is handled in a worker thread.
* `NSYS_UCP_COMM_PROGRESS`: (enabled by default) If set to `0`, tracking of
  (process-local) UCP communication progress is disabled. The progress tracking
  uses UCP completion callbacks.
* `NSYS_UCP_COMM_PARAMS`: (enabled by default) If set to `0`, UCP communication
  parameters (tag, remote worker UID, packed message size, buffer address) will
  not be recorded. Recording the remote worker UID requires UCX >= 1.12.0.
  Recording the packed message size requires UCX >= 1.14.0.

<a id="id12"></a>

<a id="ucx-functions-traced"></a>
### UCX functions traced

```
ucp_am_send_nb[x]
ucp_am_recv_data_nbx
ucp_am_data_release
ucp_atomic_{add{32,64},cswap{32,64},fadd{32,64},swap{32,64}}
ucp_atomic_{post,fetch_nb,op_nbx}
ucp_cleanup
ucp_config_{modify,read,release}
ucp_disconnect_nb
ucp_dt_{create_generic,destroy}
ucp_ep_{create,destroy,modify_nb,close_nbx}
ucp_ep_flush[{_nb,_nbx}]
ucp_listener_{create,destroy,query,reject}
ucp_mem_{advise,map,unmap,query}
ucp_{put,get}[_nbi]
ucp_{put,get}_nb[x]
ucp_request_{alloc,cancel,is_completed}
ucp_rkey_{buffer_release,destroy,pack,ptr}
ucp_stream_data_release
ucp_stream_recv_data_nb
ucp_stream_{send,recv}_nb[x]
ucp_stream_worker_poll
ucp_tag_msg_recv_nb[x]
ucp_tag_{send,recv}_nbr
ucp_tag_{send,recv}_nb[x]
ucp_tag_send_sync_nb[x]
ucp_worker_{create,destroy,get_address,get_efd,arm,fence,wait,signal,wait_mem}
ucp_worker_flush[{_nb,_nbx}]
ucp_worker_set_am_{handler,recv_handler}
```

**UCX Functions Not Traced:**

```
ucp_config_print
ucp_conn_request_query
ucp_context_{query,print_info}
ucp_get_version[_string]
ucp_ep_{close_nb,print_info,query,rkey_unpack}
ucp_mem_print_info
ucp_request_{check_status,free,query,release,test}
ucp_stream_recv_request_test
ucp_tag_probe_nb
ucp_tag_recv_request_test
ucp_worker_{address_query,print_info,progress,query,release_address}
```

Additional API functions from other UCX layers may be added in a future version of the product.

<a id="nvidia-nvshmem-and-nccl-trace"></a>
## NVIDIA NVSHMEM and NCCL Trace

The NVIDIA network communication libraries NVSHMEM and NCCL have been instrumented using NVTX annotations. To enable tracing these libraries in Nsight Systems, turn on NVTX tracing in the GUI or CLI. To enable the NVTX instrumentation of the NVSHMEM library, make sure that the environment variable `NVSHMEM_NVTX` is set properly, e.g. `NVSHMEM_NVTX=common`.

<a id="nic-metric-sampling"></a>
## NIC Metric Sampling

**Overview**

NVIDIA ConnectX smart network interface cards (smart NICs) offer advanced hardware offloads and accelerations for network operations. Viewing smart NICs metrics, on Nsight Systems timeline, enables developers to better understand their application’s network usage. Developers can use this information to optimize the application’s performance.

**Limitations/Requirements**

* NIC metric sampling supports NVIDIA ConnectX boards starting with ConnectX 5
* NIC metric sampling is supported on Linux x86\_64 and ARM Server (SBSA) machines only, having minimum Linux kernel 4.12 and minimum MLNX\_OFED 4.1. You can download the latest and archived versions of the MLX\_OFED driver from the [MLNX\_OFED Download Center](https://network.nvidia.com/products/infiniband-drivers/linux/mlnx_ofed/). If collecting NIC metrics within a container, make sure that the container has access to the driver on the host machine. To check manually if OFED is installed and get its version you can run:

  + `/usr/bin/ofed_info`
  + `cat /sys/module/"$(cat /proc/modules | grep -o -E "^mlx._core")"/version`
* It might take several hundreds of milliseconds for the NIC metrics collector to initialize. Thus, we recommend that the profiling session should last at least 1 second when collecting NIC metrics.

To check if the target system meets the requirements for NIC metrics collection you can run `nsys status --network`.

**Collecting NIC Metrics Using the Command Line**

To collect NIC performance metrics, using Nsight Systems CLI, add the `--nic-metrics` command line switch:

```
nsys profile --nic-metrics=true my_app
```

![NIC metric sampling screenshot](https://archive.docs.nvidia.com/nsight-systems/2024.3/_images/nic-metrics-sampling.png)

**Available Metrics**

* **Bytes sent** - Number of bytes sent through all NIC ports.
* **Bytes received** - Number of bytes received by all NIC ports.
* **Average sent packet size** - Average byte size of packets sent through all NIC ports.
* **Average received packet size** - Average byte size of packets received by all NIC ports.
* **CNPs sent** - Number of congestion notification packets sent by the NIC.
* **CNPs received** - Number of congestion notification packets received and handled by the NIC.
* **Send waits** - The number of ticks during which ports had data to transmit but no data was sent during the entire tick (either because of insufficient credits or because of lack of arbitration)

Note: Each one of the mentioned metrics is shown only if it has non-zero value during profiling.

**Usage Examples**

* The `Bytes sent/sec` and the `Bytes received/sec` metrics enables identifying idle and busy NIC times.

  + Developers may shift network operations from busy to idle times to reduce network congestion and latency.
  + Developers can use idle NIC times to send additional data without reducing application performance.
* CNPs (congestion notification packets) received/sent and Send waits metrics may explain network latencies. A developer seeing the time periods when the network was congested may rewrite his algorithm to avoid the observed congestions.

<a id="infiniband-switch-metric-sampling"></a>
## InfiniBand Switch Metric Sampling

NVIDIA Quantum InfiniBand switches offer high-bandwidth, low-latency communication. Viewing switch metrics, on Nsight Systems timeline, enables developers to better understand their application’s network usage. Developers can use this information to optimize the application’s performance.

**Limitations/Requirements**

IB switch metric sampling supports all NVIDIA Quantum switches. The user needs to have permission to query the InfiniBand switch metrics.

To check if the current user has permissions to query the InfiniBand switch metrics, check that the user have permission to access /dev/umad

To give user permissions to query InfiniBand switch metrics on RedHat systems, follow the directions at [RedHat Solutions](https://access.redhat.com/solutions/5929621).

To collect InfiniBand switch performance metric, using Nsight Systems CLI, add the `--ib-switch-metrics-device` command line switch, followed by a comma separated list of InfiniBand switch GUIDs. For example:

```
nsys profile --ib-switch-metrics-device=<IB switch GUID> my_app
```

To get a list of InfiniBand switches, reachable by a given NIC, use:

```
sudo ibswitches -C <nic name>
```

![InfiniBand Switch performance metrics sampling screenshot](https://archive.docs.nvidia.com/nsight-systems/2024.3/_images/ib-switch-metrics-sampling.png)

**Available Metrics**

* **Bytes sent** - Number of bytes sent through all switch ports
* **Bytes received** - Number of bytes received by all switch ports
* **Send waits** - The number of ticks during which switch ports, selected by PortSelect, had data to transmit but no data was sent during the entire tick (either because of insufficient credits or of lack of arbitration)
* **Average sent packet size** - Average sent InfiniBand packet size
* **Average received packet size** - Average received InfiniBand packet size

<a id="infiniband-switch-congestion-events"></a>
## InfiniBand Switch Congestion Events

<a id="id13"></a>
### Overview

NVIDIA Quantum InfiniBand switches offer high-bandwidth, low-latency communication.

When a switch egress port is congested, packets wait in the egress port queue
before being sent out of the switch. This increases the latency of these
packets.

Nsight Systems Workstation Edition gives you the ability to view when switch egress ports are
congested on the Nsight Systems timeline. This enables developers to better
understand latencies that are caused by the application’s network usage.
Developers can use this information to optimize the application’s performance.

<a id="id14"></a>
### Limitations/Requirements

IB switch congestion events support requires:

* Quantum 2 switch or newer
* Having firmware version 31.2012.1068 or higher
* User need to have permission to send management datagrams

To get a list of InfiniBand switches, reachable by a given NIC, use:
`sudo ibswitches -C <nic name>`

To check if the current user has permissions to send management datagrams, check
that the user has permission to access `/dev/umad`. To give user permissions
to query InfiniBand switch metrics on RedHat systems, follow the directions given
at RedHat Solutions.

<a id="using-the-command-line"></a>
### Using the Command Line

To collect InfiniBand switch congestion events, using Nsight Systems CLI, add
the following command line switches:

* `ib-switch-congestion-device`
  This should be followed by a comma separated list of InfiniBand switch GUIDs,
  from which congestion events will be collected.
* `ib-switch-congestion-nic-device`
  This should be followed by the name of the NIC (HCA) through which InfiniBand
  switches will be accessed. The profiled InfiniBand switches should be reachable
  by this NIC.
* `ib-switch-congestion-percent`
  This defines the percent of InfiniBand switch congestion events to be collected.
  This option enables reducing the network bandwidth consumed by reporting
  congestion events. Values are in the [1,100] range.
* `ib-switch-congestion-threshold-high`
  This defines the high threshold for InfiniBand switch egress port queue size.
  When a packet enters an InfiniBand switch, its data is stored at an ingress port
  buffer. A pointer to the packet’s data is inserted into the egress port’s queue,
  from which the packet will be exiting the switch. At that point, the threshold
  given by this command switch is compared to the egress queue data size. If the
  queue data size exceeds the threshold, a congestion event is reported. The
  threshold is given in percent of the ingress port size. An egress port queue can
  point to data coming from multiple ingress port buffers, therefore the threshold
  can be bigger than 100%. Values are in the [1,1023] range

![infiniband congestion sampling screenshot](https://archive.docs.nvidia.com/nsight-systems/2024.3/_images/ib-congestion.png)

<a id="infiniband-network-information"></a>
## InfiniBand Network Information

**Overview**

By default, Nsight Systems displays low-level identifiers like LIDs (Local
Identifiers) and GUIDs (Globally Unique Identifiers). Instead, Nsight Systems
can leverage InfiniBand network information to display the actual names of nodes
and switches. This makes the Nsight Systems reports much more intuitive and
easier to understand at a glance.

InfiniBand network information discovery is done using the ibdiagnet utility.
Either:

> * Run ibdiagnet and store the generated network information files to be later
>   used by Nsight Systems. - This method is useful for large networks, where
>   ibdiagnet’s network discovery time may be long, and for networks where only
>   administrators have permissions to query the network information.
> * A user can ask Nsight Systems to run ibdiagnet to collect the network
>   information during the profiling session. - This method is useful for small networks.

**Limitations/Requirements**

The user needs to have permission to send MADs (management datagrams). To check
if you have permission to send MADs, check if you can access the
/dev/infiniband/umad\* files. To give user permissions to send MADs on RedHat
systems, follow the directions at [RedHat Solutions](https://access.redhat.com/solutions/5929621).

**Relevant Switches**

The following Nsight Systems command line switches enable collecting InfiniBand
network information:

> * `ib-net-info-devices`
>   :   This should be followed by a comma separated list
>       of NIC names, from which ibdiagnet will run network discovery. The results
>       of the network discovery will be automatically loaded into Nsight Systems.
> * `ib-net-info-files`
>   :   This should be followed by a comma separated list of
>       pre-generated ibdiagnet db\_csv file paths, which Nsight Systems will read.
> * `ib-net-info-output`
>   :   This should be followed by a path of a directory
>       into which Nsight Systems will store the ibdiagnet network discovery data.
>       These files will be used by the `ib-net-info-devices` command
>       line switch. This command line switch can only be used together with the
>       `ib-net-info-devices` command line switch.
>
> > [![InfiniBand network information](https://archive.docs.nvidia.com/nsight-systems/2024.3/_images/ib-network-info.png)](https://archive.docs.nvidia.com/nsight-systems/2024.3/_images/ib-network-info.png)

The above image displays a congestion event. InfiniBand network information is
used for displaying node and switch names instead of LIDs.

<a id="aws-efa-plugin"></a>

<a id="amazon-aws-efa-network-counters-preview"></a>
## Amazon AWS EFA Network Counters (preview)

Nsight Systems can now periodically sample performance counters for
AWS Elastic Fabric Adapters (EFAs) and plot it on the timeline in the GUI.
This enables developers to analyze how network communications may be
involved with the critical path of their multi-node application.
Created in collaboration with AWS, this plugin will
work on [AWS EC2 NVIDIA GPU accelerated compute instances](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/efa.html#efa-instance-types/) .

The manifest file for this plugin can be found in the
`<target-platform-folder>/plugins/efa_metrics directory`:

```
PluginName: efa_metrics
ExecutablePath: nic_sampler
Description: Collects AWS EFA Infiniband and Ethernet metrics
ExtendedDescription: |
  Usage and available arguments:
    -efa                Sample all AWS EFAs (default true)
    -efa-non-rdma       Sample Infiniband non-RDMA counters
    -efa-work-requests  Sample Infiniband WorkRequest counters
    -errors             Sample error counters
    -eth <string>       Comma separate list of net adapter names seen in /sys/class/net/
    -freq <int>         Target sample frequency in hertz (default 10)
    -packets            Sample packet counters
    -print              Print samples to StdOut, not just submit NVTX
    -struct             Sample as structs rather than individual fields
  If -eth=all the tool will attempt to filter only physical adapters.
  -mode=counters is required to activate NVTX Counters (to produce graphs).
```

This collector is the first use case for the [Nsight Systems Plugins (Preview)](26-adding-your-own-collection-to-a-report.md#nsight-systems-plugins)
system.
