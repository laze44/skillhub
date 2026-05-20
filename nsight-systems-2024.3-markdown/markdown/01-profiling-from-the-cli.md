<a id="cli-profiling"></a>

<a id="profiling-from-the-cli"></a>
# Profiling from the CLI

<a id="installing-the-cli-on-your-target"></a>
## Installing the CLI on Your Target

The Nsight Systems CLI provides a simple interface to collect on a target without
using the GUI. The collected data can then be copied to any system and analyzed
later.

The CLI is distributed in the Target directory of the standard Nsight Systems
download package.

If you wish to run the CLI without root (recommended mode), you will want to
install in a directory where you have full access.

Note that you must run the CLI on Windows as administrator.

<a id="command-line-options"></a>
## Command Line Options

The Nsight Systems command lines can have one of two forms:

```
nsys [global_option]
```

or

```
nsys [command_switch][optional command_switch_options][application] [optional application_options]
```

All command line options are case sensitive. For command switch options, when short options are used, the parameters should follow the switch after a space; e.g. `-s process-tree`. When long options are used, the switch should be followed by an equal sign and then the parameter(s); e.g. `--sample=process-tree`.

For this version of Nsight Systems, if you launch a process from the command line to begin analysis, the launched process will be terminated when collection is complete, including runs with `--duration` set, unless the user specifies the `--kill none` option (details below). The exception is that if the user uses NVTX, cudaProfilerStart/Stop, or hotkeys to control the duration, the application will continue unless `--kill` is set.

The Nsight Systems CLI supports concurrent analysis by using sessions. Each Nsight Systems session is defined by a sequence of CLI commands that define one or more collections (e.g. when and what data is collected). A session begins with either a start, launch, or profile command. A session ends with a shutdown command, when a profile command terminates, or, if requested, when all the process tree(s) launched in the session exit. Multiple sessions can run concurrently on the same system.

<a id="cli-global-options"></a>
### CLI Global Options

| Short | Long | Description |
| --- | --- | --- |
| -h | `--help` | Help message providing information about available command switches and their options. |
| -v | `--version` | Output Nsight Systems CLI version information. |

<a id="cli-command-switches"></a>
## CLI Command Switches

The Nsight Systems command line interface can be used in two modes. You may
launch your application and begin analysis with options specified to the
`nsys profile` command. Alternatively, you can control the launch of an
application and data collection using interactive CLI commands.

| Command | Description |
| --- | --- |
| analyze | Post process existing Nsight Systems result, either in .nsys-rep or SQLite format, to generate expert systems report. |
| cancel | Cancels an existing collection started in interactive mode. All data already collected in the current collection is discarded. |
| export | Generates an export file from an existing .nsys-rep file. For more information about the exported formats see the /documentation/nsys-exporter directory in your Nsight Systems installation directory. |
| launch | In interactive mode, launches an application in an environment that supports the requested options. The launch command can be executed before or after a start command. |
| nvprof | Special option to help with transition from legacy NVIDIA nvprof tool. Calling `nsys nvprof [options]` will provide the best available translation of `nvprof [options]` See **Migrating from NVIDIA nvprof** topic for details. No additional functionality of nsys will be available when using this option. |
| profile | A fully formed profiling description requiring and accepting no further input. The command switch options used (see below table) determine when the collection starts, stops, what collectors are used (e.g. API trace, IP sampling, etc.), what processes are monitored, etc. |
| recipe | Post process multiple existing Nsight Systems results to generate statistical information and create various plots. See **Multi-Report Analysis** topic for details. |
| sessions | Gives information about all sessions running on the system. |
| shutdown | Disconnects the CLI process from the launched application and forces the CLI process to exit. If a collection is pending or active, it is cancelled |
| start | Start a collection in interactive mode. The start command can be executed before or after a launch command. |
| stats | Post process existing Nsight Systems result, either in .nsys-rep or SQLite format, to generate statistical information. |
| status | Reports on the status of a CLI-based collection or the suitability of the profiling environment. |
| stop | Stop a collection that was started in interactive mode. When executed, all active collections stop, the CLI process terminates but the application continues running. |

<a id="cli-profile-command-switch-options"></a>
### CLI Profile Command Switch Options

After choosing the `profile` command switch, the following options are available. Usage:

```
nsys [global-options] profile [options] [application] [application-arguments]
```

| Short | Long | Possible Parameters | Default | Switch Description |
| --- | --- | --- | --- | --- |
|  | `--accelerator-trace` | none,tegra-accelerators | none | Collect other accelerators workload trace from the hardware engine units. Available in Nsight Systems Embedded Platforms Edition only. |
|  | `--auto-report-name` | true, false | false | Derive report file name from collected data uses details of profiled graphics application. Format: [Process Name][GPU Name][Window Resolution][Graphics API] Timestamp .nsys-rep If true, automatically generate report file names. |
| -b | `--backtrace` | auto,fp,lbr,dwarf,none |  | Select the backtrace method to use while sampling. The option ‘lbr’ uses Intel(c) Corporation’s Last Branch Record registers, available only with Intel(c) CPUs codenamed Haswell and later. The option ‘fp’ is frame pointer and assumes that frame pointers were enabled during compilation. The option ‘dwarf’ uses DWARF’s CFI (Call Frame Information). Setting the value to ‘none’ can reduce collection overhead. |
| -c | `--capture-range` | none, cudaProfilerApi, hotkey, nvtx | none | When `--capture-range` is used, profiling will start only when appropriate start API or hotkey is invoked. If `--capture-range` is set to none, start/stop API calls and hotkeys will be ignored. Note: Hotkey works for graphic applications only. |
|  | `--capture-range-end` | none, stop, stop-shutdown, repeat[:N], repeat-shutdown:N | stop-shutdown | Specify the desired behavior when a capture range ends. Applicable only when used along with `--capture-range` option. If `none`, capture range end will be ignored. If `stop`, collection will stop at capture range end. Any subsequent capture ranges will be ignored. Target app will continue running. If `stop-shutdown`, collection will stop at capture range end and session will be shutdown. If `repeat[:N]`, collection will stop at capture range end and subsequent capture ranges will trigger more collections. Use the optional `:N` to specify max number of capture ranges to be honored. Any subsequent capture ranges will be ignored once N capture ranges are collected. If `repeat-shutdown:N`, same behavior as `repeat:N` but session will be shutdown after N ranges. For `stop-shutdown` and `repeat-shutdown:N`, as always, use `--kill` option to specify whether target app should be terminated when shutting down session. |
|  | `--clock-frequency-changes` | true, false | false | Collect clock frequency changes. Available only in Nsight Systems Embedded Platforms Edition and Arm server (SBSA) platforms |
|  | `--command-file` | < filename > | none | Open a file that contains profile switches and parse the switches. Note additional switches on the command line will override switches in the file. This flag can be specified more than once. |
|  | `--cpu-cluster-events` | 0x16, 0x17, …, none | none | Collect per-cluster Uncore PMU counters. Multiple values can be selected, separated by commas only (no spaces). Use the `--cpu-cluster-events=help` switch to see the full list of values. Available in Nsight Systems Embedded Platforms Edition only. |
|  | `--cpu-core-events` (Nsight Systems Embedded Platforms Edition) | 0x11,0x13,…,none | none | Collect per-core PMU counters. Multiple values can be selected, separated by commas only (no spaces). Use the `--cpu-core-events=help` switch to see the full list of values. |
|  | `--cpu-core-events` (not Nsight Systems Embedded Platforms Edition ) | ‘help’ or the end users selected events in the format ‘x,y’ | ‘2’ i.e. Instructions Retired | Select the CPU Core events to sample. Use the `--cpu-core-events=help` switch to see the full list of events and the number of events that can be collected simultaneously. Multiple values can be selected, separated by commas only (no spaces). Use the `--event-sample` switch to enable. |
|  | `--cpu-core-metrics` | 0,1,2,…,none | none | Collect metrics on the CPU core. Multiple values can be selected, separated by commas only (no spaces). Use the `--cpu-core-metrics=help` switch to see the full list of values. Note: Only available on Grace. |
|  | `--cpu-socket-events` | 0x2a, 0x2c, …, none | none | Collect per-socket Uncore PMU counters. Multiple values can be selected, separated by commas only (no spaces). Use the `--cpu-socket-events=help` switch to see the full list of values. Available in Nsight Systems Embedded Platforms Edition only. |
|  | `--cpuctxsw` | process-tree, system-wide, none | process-tree | Trace OS thread scheduling activity. Select ‘none’ to disable tracing CPU context switches. Depending on the platform, some values may require admin or root privileges. Note: if the `--sample` switch is set to a value other than ‘none’, the `--cpuctxsw` setting is hardcoded to the same value as the `--sample` switch. If `--sample=none` and a target application is launched, the default is ‘process-tree’, otherwise the default is ‘none’. Requires `--sampling-trigger=perf` switch in Nsight Systems Embedded Platforms Edition |
|  | `--cuda-flush-interval` | milliseconds | See Description | Set the interval, in milliseconds, when buffered CUDA data is automatically saved to storage. CUDA data buffer saves may cause profiler overhead. Buffer save behavior can be controlled with this switch. If the CUDA flush interval is set to 0 on systems running CUDA 11.0 or newer, buffers are saved when they fill. If a flush interval is set to a non-zero value on such systems, buffers are saved only when the flush interval expires. If a flush interval is set and the profiler runs out of available buffers before the flush interval expires, additional buffers will be allocated as needed. In this case, setting a flush interval can reduce buffer save overhead but increase memory use by the profiler. If the flush interval is set to 0 on systems running older versions of CUDA, buffers are saved at the end of the collection. If the profiler runs out of available buffers, additional buffers are allocated as needed. If a flush interval is set to a non-zero value on such systems, buffers are saved when the flush interval expires. A cuCtxSynchronize call may be inserted into the workflow before the buffers are saved which will cause application overhead. In this case, setting a flush interval can reduce memory use by the profiler but may increase save overhead. For collections over 30 seconds an interval of 10 seconds is recommended. Default is 10000 for Nsight Systems Embedded Platforms Edition and 0 otherwise. |
|  | `--cuda-graph-trace` | graph, node | graph | If ‘graph’ is selected, CUDA graphs will be traced as a whole and node activities will not be collected. This will reduce overhead to a minimum, but requires CUDA driver version 515.43 or higher. If ‘node’ is selected, node activities will be collected, but CUDA graphs will not be traced as a whole. This may cause significant runtime overhead. Default is ‘graph’ if available, otherwise default is ‘node’. |
|  | `--cuda-memory-usage` | true, false | false | Track the GPU memory usage by CUDA kernels. Applicable only when CUDA tracing is enabled. Note: This feature may cause significant runtime overhead. |
|  | `--cuda-um-cpu-page-faults` | true, false | false | This switch tracks the page faults that occur when CPU code tries to access a memory page that resides on the device. Note that this feature may cause significant runtime overhead. Not available on Nsight Systems Embedded Platforms Edition. |
|  | `--cuda-um-gpu-page-faults` | true, false | false | This switch tracks the page faults that occur when GPU code tries to access a memory page that resides on the host. Note that this feature may cause significant runtime overhead. Not available on Nsight Systems Embedded Platforms Edition. |
|  | `--cudabacktrace` | all, none, kernel, memory, sync, other | none | When tracing CUDA APIs, enable the collection of a backtrace when a CUDA API is invoked. Significant runtime overhead may occur. Values may be combined using ‘,’. Each value except ‘none’ may be appended with a threshold after ‘:’. Threshold is duration, in nanoseconds, that CUDA APIs must execute before backtraces are collected, e.g. ‘kernel:500’. Default value for each threshold is 1000ns (1us). Note: CPU sampling must be enabled. |
| -y | `--delay` | < seconds > | 0 | Collection start delay in seconds. |
| -d | `--duration` | < seconds > | NA | Collection duration in seconds, duration must be greater than zero. The launched process will be terminated when the specified profiling duration expires unless the user specifies the `--kill` none option (details below). |
|  | `--duration-frames` | 60 <= integer |  | Stop the recording session after this many frames have been captured. Note when it is selected cannot include any other stop options. If not specified, the default is disabled. |
|  | `--dx-force-declare-adapter-removal-support` | true, false | false | The Nsight Systems trace initialization involves creating a D3D device and discarding it. Enabling this flag makes a call to DXGIDeclareAdapterRemovalSupport() before device creation. Requires DX11 or DX12 trace to be enabled. |
|  | `--dx12-gpu-workload` | true, false, individual, batch, none | individual | If individual or true, trace each DX12 workload’s GPU activity individually. If batch, trace DX12 workloads’ GPU activity in ExecuteCommandLists call batches. If none or false, do not trace DX12 workloads’ GPU activity. Note that this switch is applicable only when `--trace=dx12` is specified. This option is only supported on Windows targets. |
|  | `--dx12-wait-calls` | true, false | true | If true, trace wait calls that block on fences for DX12. Note that this switch is applicable only when `--trace=dx12` is specified. This option is only supported on Windows targets. |
|  | `--el1-sampling` | true, false | false | Enable EL1 sampling. Available in Nsight Systems Embedded Platforms Edition only. |
|  | `--el1-sampling-config` | < filepath config.json > | none | EL1 sampling config. Available in Nsight Systems Embedded Platforms Edition only. |
| -e | `--env-var` | A=B | NA | Set environment variable(s) for the application process to be launched. Environment variables should be defined as A=B. Multiple environment variables can be specified as A=B,C=D. |
|  | `--etw-provider` | “<name>,<guid>”, or path to JSON file | none | Add custom ETW trace provider(s). If you want to specify more attributes than Name and GUID, provide a JSON configuration file as as outlined below. This switch can be used multiple times to add multiple providers. Note: Only available for Windows targets. |
|  | `--event-sample` | system-wide, none | none | Use the `--cpu-core-events=help` and the `--os-events=help` switches to see the full list of events. If event sampling is enabled and no events are selected, the CPU Core event ‘Instructions Retired’ is selected by default. Not available on Nsight Systems Embedded Platforms Edition. |
|  | `--event-sampling-frequency` | Integers from 1 to 20 Hz | 3 | The sampling frequency used to collect event counts. Minimum event sampling frequency is 1 Hz. Maximum event sampling frequency is 20 Hz. Not available in Nsight Systems Embedded Platforms Edition. |
|  | `--export` | arrow, hdf, json, sqlite, text, none | none | Create additional output file(s) based on the data collected. This option can be given more than once. WARNING: If the collection captures a large amount of data, creating the export file may take several minutes to complete. |
|  | `--flush-on-cudaprofilerstop` | true, false | true | If set to true, any call to cudaProfilerStop() will cause the CUDA trace buffers to be flushed. Note that the CUDA trace buffers will be flushed when the collection ends, irrespective of the value of this switch. |
| -f | `--force-overwrite` | true, false | false | If true, overwrite all existing result files with same output filename (.nsys-rep, .arrows, .h5, .json, .sqlite, .txt). |
|  | `--ftrace` |  |  | Collect ftrace events. Argument should list events to collect as: subsystem1/event1,subsystem2/event2. Requires root. No ftrace events are collected by default. |
|  | `--ftrace-keep-user-config` |  |  | Skip initial ftrace setup and collect already configured events. Default resets the ftrace configuration. |
|  | `--gpu-metrics-device` | GPU ID, help, all, none | none | Collect GPU Metrics from specified devices. Determine GPU IDs by using `--gpu-metrics-device=help` switch. |
|  | `--gpu-metrics-frequency` | integer | 10000 | Specify GPU Metrics sampling frequency. Minimum supported frequency is 10 (Hz). Maximum supported frequency is 200000 (Hz). |
|  | `--gpu-metrics-set` | alias, file:<file name> | see description | Specify metric set for GPU Metrics. The argument must be one of the aliases reported by `--gpu-metrics-set=help` switch, or a path to a metric config file prefixed by `file:`. The default is the first metric set that supports all selected GPUs. |
|  | `--gpu-video-device` | help, <id1,id2,…>, all, none | none | Analyze video devices. `--help` gives a list of supported devices, reason for unsupported devices and IDs. `<id1,id2,...>` turns on the feature for the specified devices only. |
|  | `--gpuctxsw` | true,false | false | Trace GPU context switches. Note that this requires driver r435.17 or later and root permission. |
|  | `--help` | <tag> | none | Print the help message. The option can take one optional argument that will be used as a tag. If a tag is provided, only options relevant to the tag will be printed. |
|  | `--hotkey-capture` | ‘F1’ to ‘F12’ | ‘F12’ | Hotkey to trigger the profiling session. Note that this switch is applicable only when `--capture-range=hotkey` is specified. |
|  | `--ib-net-info-devices` | <NIC names> | none | A comma-separated list of NIC names. The NICs which `ibdiagnet` will use for networks discovery. This option creates the ibdiagnet files to be used for collecting network information. Example value: ‘mlx5\_0,mlx5\_1’. If the `--ib-net-info-output` option is set then Nsight Systems will store the network information at that path. Otherwise it will be created at a temporary path and will be discarded after processing. If more than one NIC was specified, only the last network information file will be saved. Note that this option should not be used together with the `--ib-net-info-files` option. |
|  | `--ib-net-info-files` | <file paths> | none | A comma-separated list of file paths. Paths of an existing ibdiagnet db\_csv files, containing networks information data. Nsight Systems will read the networks information from these files. Don’t use ‘~’ alias within the path. Note that this option should not be used together with the `--ib-net-info-devices` option. |
|  | `--ib-net-info-output` | <directory path> | none | Sets the path of a directory into which ibdiagnet network discovery data will be written. Use this option together with the `--ib-net-info-devices` option. Don’t use ‘~’’ alias within the path. |
|  | `--ib-switch-congestion-device` | <IB switch GUIDs> | none | A comma-separated list of InfiniBand switch GUIDs. Collect InfiniBand switch congestion events from switches identified by the specified GUIDs. This switch can be used multiple times. System scope. Use the –ib-switch-congestion-nic-device, –ib-switch-congestion-percent, and –ib-switch-congestion-threshold-high switches to further control how congestion events are collected. |
|  | `--ib-switch-congestion-nic-device` | <NIC name> | none | The name of the NIC (HCA) through which InfiniBand switches will be accessed. By default, the first active NIC will be used. One way to find a NIC’s name is via the ibnetdiscover –Hca\_list | grep “$(hostname)” command. Example usage: –ib-switch-congestion-nic-device=mlx5\_3 |
|  | `--ib-switch-congestion-percent` | 1 <= integer <= 100 | 50 | Percent of InfiniBand switch congestion events to be collected. This option enables reducing the network bandwidth consumed by reporting congestion events. |
|  | `--ib-switch-congestion-threshold-high` | 1 <= integer <= 1023 | 75 | High threshold percentage for InfiniBand switch egress port buffer size. Before a packet leaves an InfiniBand switch, it is stored at an egress port buffer. The buffer’s size is checked and if it exceeds the given threshold percentage, a congestion event is reported. The percentage can be greater than 100. |
|  | `--ib-switch-metrics-device` | <IB switch GUIDs> | none | A comma-separated list of InfiniBand switch GUIDs. Collect metrics from the specified InfiniBand switches. This switch can be used multiple times. System scope. |
| -n | `--inherit-environment` | true, false | true | When true, the current environment variables and the tool’s environment variables will be specified for the launched process. When false, only the tool’s environment variables will be specified for the launched process. |
|  | `--injection-use-detours` | true,false | true | Use detours for injection. If false, process injection will be performed by windows hooks which allows it to bypass anti-cheat software. |
|  | `--isr` | true, false | false | Trace Interrupt Service Routines (ISRs) and Deferred Procedure Calls (DPCs). Requires administrative privileges. Available only on Windows devices. |
|  | `--kill` | none, sigkill, sigterm, signal number | sigterm | Send signal to the target application’s process group. Can be used with `--duration` or range markers. |
|  | `--mpi-impl` | openmpi,mpich | openmpi | When using `--trace=mpi` to trace MPI APIs use `--mpi-impl` to specify which MPI implementation the application is using. If no MPI implementation is specified, nsys tries to automatically detect it based on the dynamic linker’s search path. If this fails, ‘openmpi’ is used. Calling `--mpi-impl` without `--trace=mpi` is not supported. |
|  | `--nic-metrics` | true, false | false | Collect metrics from supported NIC/HCA devices. System scope. Not available on Nsight Systems Embedded Platforms Edition. |
| -p | `--nvtx-capture` | range@domain, range, range@\* | none | Specify NVTX range and domain to trigger the profiling session. This option is applicable only when used along with `--capture-range=nvtx`. |
|  | `--nvtx-domain-exclude` | default, <domain\_names> |  | Choose to exclude NVTX events from a comma separated list of domains. ‘default’ excludes NVTX events without a domain. A domain with this name or commas in a domain name must be escaped with ‘\’. Note: Only one of `--nvtx-domain-include` and `--nvtx-domain-exclude` can be used. This option is only applicable when `--trace=nvtx` is specified. |
|  | `--nvtx-domain-include` | default, <domain\_names> |  | Choose to only include NVTX events from a comma separated list of domains. ‘default’ filters the NVTX default domain. A domain with this name or commas in a domain name must be escaped with ‘\’. Note: Only one of `--nvtx-domain-include` and `--nvtx-domain-exclude` can be used. This option is only applicable when `--trace=nvtx` is specified. |
|  | `--python-functions-trace` | <json\_file> |  | Specify the path to the JSON file containing the requested NVTX annotations. |
|  | `--opengl-gpu-workload` | true, false | true | If true, trace the OpenGL workloads’ GPU activity. Note that this switch is applicable only when `--trace=opengl` is specified. |
|  | `--os-events` | ‘help’ or the end users selected events in the format ‘x,y’ |  | Select the OS events to sample. Use the `--os-events=help` switch to see the full list of events. Multiple values can be selected, separated by commas only (no spaces). Use the `--event-sample` switch to enable. Not available on Nsight Systems Embedded Platforms Edition. |
|  | `--osrt-backtrace-depth` | integer | 24 | Set the depth for the backtraces collected for OS runtime libraries calls. |
|  | `--osrt-backtrace-stack-size` | integer | 6144 | Set the stack dump size, in bytes, to generate backtraces for OS runtime libraries calls. |
|  | `--osrt-backtrace-threshold` | nanoseconds | 80000 | Set the duration, in nanoseconds, that all OS runtime libraries calls must execute before backtraces are collected. |
|  | `--osrt-threshold` | < nanoseconds > | 1000 ns | Set the duration, in nanoseconds, that Operating System Runtime (osrt) APIs must execute before they are traced. Values significantly less than 1000 may cause significant overhead and result in extremely large result files. |
| -o | `--output` | < filename > | report# | Set report file name. Any %q{ENV\_VAR} pattern in the filename will be substituted with the value of the environment variable. Any %h pattern in the filename will be substituted with the hostname of the system. Any %p pattern in the filename will be substituted with the PID of the target process or the PID of the root process if there is a process tree. Any %% pattern in the filename will be substituted with %. Default is report#.{nsys-rep,sqlite,h5,txt,arrows,json} in the working directory. |
|  | `--process-scope` | main, process-tree, system-wide | main | Select which process(es) to trace. Available in Nsight Systems Embedded Platforms Edition only. Nsight Systems Workstation Edition will always trace system-wide in this version of the tool. |
|  | `--python-backtrace` | cuda, none, false | none | Collect Python backtrace event when tracing the selected API’s trigger. This option is supported on Arm server (SBSA) platforms and x86 Linux targets. Note: the selected API tracing must be enabled. For example, `--cudabacktrace` must be set when using `--python-backtrace=cuda`. |
|  | `--python-sampling` | true, false | false | Collect Python backtrace sampling events. This option is supported on Arm server (SBSA) platforms, x86 Linux and Windows targets. Note: When profiling Python-only workflows, consider disabling the CPU sampling option to reduce overhead. |
|  | `--python-sampling-frequency` | 1 < integers < 2000 | 1000 | Specify the Python sampling frequency. The minimum supported frequency is 1Hz. The maximum supported frequency is 2KHz. This option is ignored if the `--python-sampling` option is set to false. |
|  | `--qnx-kernel-events` | class/event,event, class/event:mode, class:mode,help,none | none | Multiple values can be selected, separated by commas only (no spaces). See the `--qnx-kernel-events-mode` switch description for ‘:mode’ format. Use the `--qnx-kernel-events=help` switch to see the full list of values. Example: `--qnx-kernel-events=8/1:system:wide,_NTO_TRACE_THREAD:process:fast, \_NTO_TRACE_KERCALLENTER/\__KER_BAD,_NTO_TRACE_COMM,13`. Collect QNX kernel events. |
|  | `--qnx-kernel-events-mode` | system,process,fast,wide | system:fast | Values are separated by a colon (‘:’) only (no spaces). ‘system’ and ‘process’ cannot be specified at the same time. ‘fast’ and ‘wide’ cannot be specified at the same time. Please check the QNX documentation to determine when to select the ‘fast’ or ‘wide’ mode. Specify the default mode for QNX kernel events collection. |
|  | `--resolve-symbols` | true,false | true | Resolve symbols of captured samples and backtraces. |
|  | `--retain-etw-files` | true, false | false | Retain ETW files generated by the trace, merge and move the files to the output directory. |
|  | `--run-as` | < username > | none | Run the target application as the specified username. If not specified, the target application will be run by the same user as Nsight Systems. Requires root privileges. Available for Linux targets only. |
| -s | `--sample` | process-tree, system-wide, none | process-tree | Select how to collect CPU IP/backtrace samples. If ‘none’ is selected, CPU sampling is disabled. Depending on the platform, some values may require admin or root privileges. If a target application is launched, the default is ‘process-tree’, otherwise, the default is ‘none’. Note: ‘system-wide’ is not available on all platforms. Note: If set to ‘none’, CPU context switch data will still be collected unless the `--cpuctxsw` switch is set to ‘none’. |
|  | `--samples-per-backtrace` | integer <= 32 | 1 | The number of CPU IP samples collected for every CPU IP/backtrace sample collected. For example, if set to 4, on the fourth CPU IP sample collected, a backtrace will also be collected. Lower values increase the amount of data collected. Higher values can reduce collection overhead and reduce the number of CPU IP samples dropped. If DWARF backtraces are collected, the default is 4, otherwise the default is 1. This option is not available on Nsight Systems Embedded Platforms Edition or on non-Linux targets. |
|  | `--sampling-frequency` | 100 < integers < 8000 | 1000 | Specify the sampling/backtracing frequency. The minimum supported frequency is 100 Hz. The maximum supported frequency is 8000 Hz. This option is supported only on QNX, Linux for Tegra, and Windows targets. |
|  | `--sampling-period` (Nsight Systems Embedded Platforms Edition) | integer | determined dynamically | The number of CPU Cycle events counted before a CPU instruction pointer (IP) sample is collected. If configured, backtraces may also be collected. The smaller the sampling period, the higher the sampling rate. Note that smaller sampling periods will increase overhead and significantly increase the size of the result file(s). Requires `--sampling-trigger=perf` switch. |
|  | `--sampling-period` (not Nsight Systems Embedded Platforms Edition) | integer | determined dynamically | The number of events counted before a CPU instruction pointer (IP) sample is collected. The event used to trigger the collection of a sample is determined dynamically. For example, on Intel based platforms, it will probably be “Reference Cycles” and on AMD platforms, “CPU Cycles”. If configured, backtraces may also be collected. The smaller the sampling period, the higher the sampling rate. Note that smaller sampling periods will increase overhead and significantly increase the size of the result file(s). This option is available only on Linux targets. |
|  | `--sampling-trigger` | timer, sched, perf, cuda | timer,sched | Specify backtrace collection trigger. Multiple APIs can be selected, separated by commas only (no spaces). Available on Nsight Systems Embedded Platforms Edition targets only. |
|  | `--session-new` | [a-Z][0-9,a-Z,spaces] | profile-<id>-<application> | Name the session created by the command. Name must start with an alphabetical character followed by printable or space characters. Any `%q{ENV_VAR}` pattern will be substituted with the value of the environment variable. Any `%h` pattern will be substituted with the hostname of the system. Any `%%` pattern will be substituted with `%`. |
| -w | `--show-output` | true, false | true | If true, send target process’s stdout and stderr streams to both the console and stdout/stderr files which are added to the report file. If false, only send target process stdout and stderr streams to the stdout/stderr files which are added to the report file. |
|  | `--soc-metrics` | true,false | false | Collect SOC Metrics. Available in Nsight Systems Embedded Platforms Edition only. |
|  | `--soc-metrics-frequency` | integer | 10000 | Specify SOC Metrics sampling frequency. Minimum supported frequency is ‘100’ (Hz). Maximum supported frequency is ‘1000000’ (Hz). Available in Nsight Systems Embedded Platforms Edition only. |
|  | `--soc-metrics-set` | alias, file:<file name> | see description | Specify metric set for SOC Metrics. The argument must be one of the aliases reported by `--soc-metrics-set=help` switch, or a path to a metric config file prefixed by `file:`. Available in Nsight Systems Embedded Platforms Edition only. |
|  | `--start-frame-index` | 1 <= integer |  | Start the recording session when the frame index reaches the frame number preceding the start frame index. Note when it is selected cannot include any other start options. If not specified, the default is disabled. |
| -Y | `--start-later` | true, false | false | Delays collection indefinitely until the nsys start command is executed for this session. Enabling this option overrides the –delay option. |
|  | `--stats` | true, false | false | Generate summary statistics after the collection. WARNING: When set to true, an SQLite database will be created after the collection. If the collection captures a large amount of data, creating the database file may take several minutes to complete. |
|  |  |  |  |  |
| -x | `--stop-on-exit` | true, false | true | If true, stop collecting automatically when the launched process has exited or when the duration expires - whichever occurs first. If false, duration must be set and the collection stops only when the duration expires. Nsight Systems does not officially support runs longer than 5 minutes. |
| -t | `--trace` | cuda, nvtx, cublas, cublas-verbose, cusparse, cusparse-verbose, cudnn, cudla, cudla-verbose, cusolver, cusolver-verbose, opengl, opengl-annotations, openacc, openmp, osrt, mpi, nvvideo, vulkan, vulkan-annotations, dx11, dx11-annotations, dx12, dx12-annotations, openxr, openxr-annotations, oshmem, ucx, wddm, tegra-accelerators, python-gil, none | cuda, opengl, nvtx, osrt | Select the API(s) to be traced. The osrt switch controls the OS runtime libraries tracing. Multiple APIs can be selected, separated by commas only (no spaces). Since OpenACC and cuXXX APIs are tightly linked with CUDA, selecting one of those APIs will automatically enable CUDA tracing. cublas, cudla, cusparse and cusolver all have XXX-verbose options available. Reflex SDK latency markers will be automatically collected when DX or vulkan API trace is enabled. See information on `--mpi-impl` option below if mpi is selected. If ‘<api>-annotations’ is selected, the corresponding API will also be traced. If the none option is selected, no APIs are traced and no other API can be selected. Note: cuddn is not available on Windows target. |
|  | `--trace-fork-before-exec` | true, false | false | If true, trace any child process after fork and before they call one of the exec functions. Beware, tracing in this interval relies on undefined behavior and might cause your application to crash or deadlock. Note: This option is only available on Linux target platforms. |
|  | `--vsync` | true, false | false | Collect vsync events. If collection of vsync events is enabled, display/display\_scanline ftrace events will also be captured. Available in Nsight Systems Embedded Platforms Edition only. |
|  | `--vulkan-gpu-workload` | true, false, individual, batch, none | individual | If individual or true, trace each Vulkan workload’s GPU activity individually. If batch, trace Vulkan workloads’ GPU activity in vkQueueSubmit call batches. If none or false, do not trace Vulkan workloads’ GPU activity. Note that this switch is applicable only when `--trace=vulkan` is specified. This option is not supported on QNX. |
|  | `--wait` | primary,all | all | If primary, the CLI will wait on the application process termination. If all, the CLI will additionally wait on re-parented processes created by the application. |
|  | `--wddm-additional-events` | true, false | true | If true, collect additional range of ETW events, including context status, allocations, sync wait and signal events, etc. Note that this switch is applicable only when `--trace=wddm` is specified. This option is only supported on Windows targets. |
|  | `--wddm-backtraces` | true, false | false | If true, collect backtraces of WDDM events. Disabling this data collection can reduce overhead for certain target applications. Note that this switch is applicable only when `--trace=wddm` is specified. This option is only supported on Windows targets. |
|  | `--xhv-trace` | < filepath pct.json > | none | Collect hypervisor trace. Available in Nsight Systems Embedded Platforms Edition only. |
|  | `--xhv-trace-events` | all, none, core, sched, irq, trap | all | Available in Nsight Systems Embedded Platforms Edition only. |

<a id="cli-analyze-command-switch-options"></a>
### CLI Analyze Command Switch Options

The `nsys analyze` command generates and outputs to the terminal a report using expert system rules on existing results. Reports are generated from an SQLite export of a .nsys-rep file. If a .nsys-rep file is specified, Nsight Systems will look for an accompanying SQLite file and use it. If no SQLite export file exists, one will be created.

After choosing the `analyze` command switch, the following options are available. Usage:

`nsys [global-options] analyze [options] [input-file]`

| Short | Long | Possible Parameters | Default | Switch Description |
| --- | --- | --- | --- | --- |
|  | `--help` | <tag> | none | Print the help message. The option can take one optional argument that will be used as a tag. If a tag is provided, only options relevant to the tag will be printed. |
| -f | `--format` | column, table, csv, tsv, json, hdoc, htable, . |  | Specify the output format. The special name “.” indicates the default format for the given output. The default format for console is column, while files and process outputs default to csv. This option may be used multiple times. Multiple formats may also be specified using a comma-separated list (<name[:args…][,name[:args…]…]>). See **Report Scripts** for options available with each format. |
|  | `--force-export` | true, false | false | Force a re-export of the SQLite file from the specified .nsys-rep file, even if an SQLite file already exists. |
|  | `--force-overwrite` | true, false | false | Overwrite any existing output files. |
|  | `--help-formats` | <format\_name>, ALL, [none] | none | With no argument, list a summary of the available output formats. If a format name is given, a more detailed explanation of the the format is displayed. If `ALL` is given, a more detailed explanation of all available formats is displayed. |
|  | `--help-rules` | <rule\_name>, ALL, [none] | none | With no argument, list available rules with a short description. If a rule name is given, a more detailed explanation of the rule is displayed. If `ALL` is given, a more detailed explanation of all available rules is displayed. |
| -o | `--output` | -, @<command>, <basename>, . | `-` | Specify the output mechanism. There are three output mechanisms: print to console, output to file, or output to command. This option may be used multiple times. Multiple outputs may also be specified using a comma-separated list. If the given output name is “-”, the output will be displayed on the console. If the output name starts with “@”, the output designates a command to run. The nsys command will be executed and the analysis output will be piped into the command. Any other output is assumed to be the base path and name for a file. If a file basename is given, the filename used will be: <basename>\_<analysis&args>.<output\_format>. The default base (including path) is the name of the SQLite file (as derived from the input file or `--sqlite` option), minus the extension. The output “.” can be used to indicate the analysis should be output to a file, and the default basename should be used. To write one or more analysis outputs to files using the default basename, use `--output`. If the output starts with “@”, the nsys command output is piped to the given command. The command is run, and the output is piped to the command’s stdin (standard-input). The command’s stdout and stderr remain attached to the console, so any output will be displayed directly to the console. Be aware there are some limitations in how the command string is parsed. No shell expansions (including \*, ?, [], and ~) are supported. The command cannot be piped to another command, nor redirected to a file using shell syntax. The command and command arguments are split on whitespace, and no quotes (within the command syntax) are supported. For commands that require complex command line syntax, it is suggested that the command be put into a shell script file, and the script designated as the output command. |
| -q | `--quiet` |  |  | Do not display verbose messages, only display errors. |
| -r | `--rule` | cuda\_memcpy\_async, cuda\_memcpy\_sync, cuda\_memset\_sync, cuda\_api\_sync, gpu\_gaps, gpu\_time\_util, dx12\_mem\_ops | all | Specify the rules(s) to execute, including any arguments. This option may be used multiple times. Multiple rules may also be specified using a comma-separated list. See **Expert Systems** section and `--help-rules` switch for details on all rules. |
|  | `--sqlite` | <file.sqlite> |  | Specify the SQLite export filename. If this file exists, it will be used. If this file doesn’t exist (or if `--force-export` was given) this file will be created from the specified .nsys-rep file before processing. This option cannot be used if the specified input file is also an SQLite file. |
|  | `--timeunit` | nsec, nanoseconds, usec, microseconds, msec, milliseconds, seconds | nanoseconds | Set basic unit of time. The argument of the switch is matched by using the longest prefix matching. Meaning that it is not necessary to write a whole word as the switch argument. It is similar to passing a “:time=<unit>” argument to every formatter, although the formatter uses more strict naming conventions. See `nsys analyze --help-formats column` for more detailed information on unit conversion. |

<a id="cli-cancel-command-switch-options"></a>
### CLI Cancel Command Switch Options

After choosing the `cancel` command switch, the following options are available. Usage:

```
nsys [global-options] cancel [options]
```

| Short | Long | Possible Parameters | Default | Switch Description |
| --- | --- | --- | --- | --- |
|  | `--help` | <tag> | none | Print the help message. The option can take one optional argument that will be used as a tag. If a tag is provided, only options relevant to the tag will be printed. |
|  | `--session` | <session identifier> | none | Cancel the collection in the given session. The option argument must represent a valid session name or ID as reported by `nsys sessions list`. Any `%q{ENV_VAR}` pattern in the option argument will be substituted with the value of the environment variable. Any `%h` pattern in the option argument will be substituted with the hostname of the system. Any `%%` pattern in the option argument will be substituted with `%`. |

<a id="cli-export-command-switch-options"></a>
### CLI Export Command Switch Options

After choosing the `export` command switch, the following options are available. Usage:

```
nsys [global-options] export [options] [nsys-rep-file]
```

| Short | Long | Possible Parameters | Default | Switch Description |
| --- | --- | --- | --- | --- |
| -f | `--force-overwrite` | true, false | false | If true, overwrite all existing result files with same output filename (nsys-rep, SQLITE, HDF, TEXT, ARROW, JSON). |
|  | `--help` | <tag> | none | Print the help message. The option can take one optional argument that will be used as a tag. If a tag is provided, only options relevant to the tag will be printed. |
| -l | `--lazy` | true, false | true | Controls if table creation is lazy or not. When true, a table will only be created when it contains data. This option will be deprecated in the future, and all exports will be non-lazy. This affects SQLite, HDF5, and Arrow exports only. |
| -o | `--output` | <filename> | <inputfile.ext> | Set the .output filename. The default is the input filename with the extension for the chosen format. |
| -q | `--quiet` | true, false | false | If true, do not display progress bar |
|  | `--separate-strings` | true,false | false | Output stored strings and thread names separately, with one value per line. This affects JSON and text output only. |
| -t | `--type` | arrow, hdf, info json, sqlite, text | sqlite | Export format type. HDF format is supported only on x86\_64 Linux and Windows |
|  | `--ts-normalize` | true, false | false | If true, all timestamp values in the report will be shifted to UTC wall-clock time, as defined by the UNIX epoch. This option can be used in conjunction with the `--ts-shift` option, in which case both adjustments will be applied. If this option is used to align a series of reports from a cluster or distributed system, the accuracy of the alignment is limited by the synchronization precision of the system clocks. For detailed analysis, the use of PTP or another high-precision synchronization methodology is recommended. NTP is unlikely to produce desirable results. This option only applies to Arrow, HDF5, and SQLite exports. |
|  | `--ts-shift` | signed integer, in nanoseconds | 0 | If given, all timestamp values in the report will be shifted by the given amount. This option can be used in conjunction with the `--ts-normalize` option, in which case both adjustments will be applied. This option can be used to “hand-align” report files captured at different times, or reports captured on distributed systems with poorly synchronized system clocks. This option only applies to Arrow, HDF5, and SQLite exports. |

<a id="cli-launch-command-switch-options"></a>
### CLI Launch Command Switch Options

After choosing the `launch` command switch, the following options are available. Usage:

```
nsys [global-options] launch [options] <application> [application-arguments]
```

| Short | Long | Possible Parameters | Default | Switch Description |
| --- | --- | --- | --- | --- |
| -b | `--backtrace` | auto,fp,lbr,dwarf,none |  | Select the backtrace method to use while sampling. The option ‘lbr’ uses Intel(c) Corporation’s Last Branch Record registers, available only with Intel(c) CPUs codenamed Haswell and later. The option ‘fp’ is frame pointer and assumes that frame pointers were enabled during compilation. The option ‘dwarf’ uses DWARF’s CFI (Call Frame Information). Setting the value to ‘none’ can reduce collection overhead. |
|  | `--clock-frequency-changes` | true, false | false | Collect clock frequency changes. Available in Nsight Systems Embedded Platforms Edition only. |
|  | `--cpu-cluster-events` | 0x16, 0x17, …, none | none | Collect per-cluster Uncore PMU counters. Multiple values can be selected, separated by commas only (no spaces). Use the `--cpu-cluster-events=help` switch to see the full list of values. Available in Nsight Systems Embedded Platforms Edition only. |
|  | `--command-file` | < filename > | none | Open a file that contains profile switches and parse the switches. Note additional switches on the command line will override switches in the file. This flag can be specified more than once. |
|  | `--cpu-core-events` (Nsight Systems Embedded Platforms Edition) | 0x11,0x13,…,none | none | Collect per-core PMU counters. Multiple values can be selected, separated by commas only (no spaces). Use the `--cpu-core-events=help` switch to see the full list of values. |
|  | `--cpu-core-metrics` | 0,1,2,…,none | none | Collect metrics on the CPU core. Multiple values can be selected, separated by commas only (no spaces). Use the `--cpu-core-metrics=help` switch to see the full list of values. Note: Only available on Grace. |
|  | `--cpu-socket-events` | 0x2a, 0x2c, …, none | none | Collect per-socket Uncore PMU counters. Multiple values can be selected, separated by commas only (no spaces). Use the `--cpu-socket-events=help` switch to see the full list of values. Available in Nsight Systems Embedded Platforms Edition only. |
|  | `--cpuctxsw` | process-tree, system-wide, none | process-tree | Trace OS thread scheduling activity. Select ‘none’ to disable tracing CPU context switches. Depending on the platform, some values may require admin or root privileges. Note: if the `--sample` switch is set to a value other than ‘none’, the `--cpuctxsw` setting is hardcoded to the same value as the `--sample` switch. If `--sample=none` and a target application is launched, the default is ‘process-tree’, otherwise the default is ‘none’. Requires `--sampling-trigger=perf` switch in Nsight Systems Embedded Platforms Edition |
|  | `--cuda-flush-interval` | milliseconds | See Description | Set the interval, in milliseconds, when buffered CUDA data is automatically saved to storage. CUDA data buffer saves may cause profiler overhead. Buffer save behavior can be controlled with this switch. If the CUDA flush interval is set to 0 on systems running CUDA 11.0 or newer, buffers are saved when they fill. If a flush interval is set to a non-zero value on such systems, buffers are saved only when the flush interval expires. If a flush interval is set and the profiler runs out of available buffers before the flush interval expires, additional buffers will be allocated as needed. In this case, setting a flush interval can reduce buffer save overhead but increase memory use by the profiler. If the flush interval is set to 0 on systems running older versions of CUDA, buffers are saved at the end of the collection. If the profiler runs out of available buffers, additional buffers are allocated as needed. If a flush interval is set to a non-zero value on such systems, buffers are saved when the flush interval expires. A cuCtxSynchronize call may be inserted into the workflow before the buffers are saved which will cause application overhead. In this case, setting a flush interval can reduce memory use by the profiler but may increase save overhead. For collections over 30 seconds an interval of 10 seconds is recommended. Default is 10000 for Nsight Systems Embedded Platforms Edition and 0 otherwise. |
|  | `--cuda-memory-usage` | true, false | false | Track the GPU memory usage by CUDA kernels. Applicable only when CUDA tracing is enabled. Note: This feature may cause significant runtime overhead. |
|  | `--cuda-um-cpu-page-faults` | true, false | false | This switch tracks the page faults that occur when CPU code tries to access a memory page that resides on the device. Note that this feature may cause significant runtime overhead. Not available on Nsight Systems Embedded Platforms Edition. |
|  | `--cuda-um-gpu-page-faults` | true, false | false | This switch tracks the page faults that occur when GPU code tries to access a memory page that resides on the host. Note that this feature may cause significant runtime overhead. Not available on Nsight Systems Embedded Platforms Edition. |
|  | `--cudabacktrace` | all, none, kernel, memory, sync, other | none | When tracing CUDA APIs, enable the collection of a backtrace when a CUDA API is invoked. Significant runtime overhead may occur. Values may be combined using ‘,’. Each value except ‘none’ may be appended with a threshold after ‘:’. Threshold is duration, in nanoseconds, that CUDA APIs must execute before backtraces are collected, e.g. ‘kernel:500’. Default value for each threshold is 1000ns (1us). Note: CPU sampling must be enabled. |
|  | `--cuda-graph-trace` | graph, node | graph | If ‘graph’ is selected, CUDA graphs will be traced as a whole and node activities will not be collected. This will reduce overhead to a minimum, but requires CUDA driver version 515.43 or higher. If ‘node’ is selected, node activities will be collected, but CUDA graphs will not be traced as a whole. This may cause significant runtime overhead. Default is ‘graph’ if available, otherwise default is ‘node’. |
|  | `--dx-force-declare-adapter-removal-support` | true, false | false | The Nsight Systems trace initialization involves creating a D3D device and discarding it. Enabling this flag makes a call to DXGIDeclareAdapterRemovalSupport() before device creation. Requires DX11 or DX12 trace to be enabled. |
|  | `--dx12-gpu-workload` | true, false, individual, batch, none | individual | If individual or true, trace each DX12 workload’s GPU activity individually. If batch, trace DX12 workloads’ GPU activity in ExecuteCommandLists call batches. If none or false, do not trace DX12 workloads’ GPU activity. Note that this switch is applicable only when `--trace=dx12` is specified. This option is only supported on Windows targets. |
|  | `--dx12-wait-calls` | true, false | true | If true, trace wait calls that block on fences for DX12. Note that this switch is applicable only when `--trace=dx12` is specified. This option is only supported on Windows targets. |
| -e | `--env-var` | A=B | NA | Set environment variable(s) for the application process to be launched. Environment variables should be defined as A=B. Multiple environment variables can be specified as A=B,C=D. |
|  | `--gpu-video-device` | help, <id1,id2,…>, all, none | none | Analyze video devices. `--help` gives a list of supported devices, reason for unsupported devices and IDs. `<id1,id2,...>` turns on the feature for the specified devices only. |
|  | `--help` | <tag> | none | Print the help message. The option can take one optional argument that will be used as a tag. If a tag is provided, only options relevant to the tag will be printed. |
|  | `--hotkey-capture` | ‘F1’ to ‘F12’ | ‘F12’ | Hotkey to trigger the profiling session. Note that this switch is applicable only when `--capture-range=hotkey` is specified. |
| -n | `--inherit-environment` | true, false | true | When true, the current environment variables and the tool’s environment variables will be specified for the launched process. When false, only the tool’s environment variables will be specified for the launched process. |
|  | `--injection-use-detours` | true,false | true | Use detours for injection. If false, process injection will be performed by windows hooks which allows it to bypass anti-cheat software. |
|  | `--isr` | true, false | false | Trace Interrupt Service Routines (ISRs) and Deferred Procedure Calls (DPCs). Requires administrative privileges. Available only on Windows devices. |
|  | `--mpi-impl` | openmpi,mpich | openmpi | When using `--trace=mpi` to trace MPI APIs use `--mpi-impl` to specify which MPI implementation the application is using. If no MPI implementation is specified, nsys tries to automatically detect it based on the dynamic linker’s search path. If this fails, ‘openmpi’ is used. Calling `--mpi-impl` without `--trace=mpi` is not supported. |
| -p | `--nvtx-capture` | range@domain, range, range@\* | none | Specify NVTX range and domain to trigger the profiling session. This option is applicable only when used along with `--capture-range=nvtx`. |
|  | `--nvtx-domain-exclude` | default, <domain\_names> |  | Choose to exclude NVTX events from a comma separated list of domains. ‘default’ excludes NVTX events without a domain. A domain with this name or commas in a domain name must be escaped with ‘\’. Note: Only one of `--nvtx-domain-include` and `--nvtx-domain-exclude` can be used. This option is only applicable when `--trace=nvtx` is specified. |
|  | `--nvtx-domain-include` | default, <domain\_names> |  | Choose to only include NVTX events from a comma separated list of domains. ‘default’ filters the NVTX default domain. A domain with this name or commas in a domain name must be escaped with ‘\’. Note: Only one of `--nvtx-domain-include` and `--nvtx-domain-exclude` can be used. This option is only applicable when `--trace=nvtx` is specified. |
|  | `--python-functions-trace` | <json\_file> |  | Specify the path to the JSON file containing the requested functions to trace. |
|  | `--opengl-gpu-workload` | true, false | true | If true, trace the OpenGL workloads’ GPU activity. Note that this switch is applicable only when `--trace=opengl` is specified. |
|  | `--os-events` | ‘help’ or the end users selected events in the format ‘x,y’ |  | Select the OS events to sample. Use the `--os-events=help` switch to see the full list of events. Multiple values can be selected, separated by commas only (no spaces). Use the `--event-sample` switch to enable. Not available on Nsight Systems Embedded Platforms Edition. |
|  | `--osrt-backtrace-depth` | integer | 24 | Set the depth for the backtraces collected for OS runtime libraries calls. |
|  | `--osrt-backtrace-stack-size` | integer | 6144 | Set the stack dump size, in bytes, to generate backtraces for OS runtime libraries calls. |
|  | `--osrt-backtrace-threshold` | nanoseconds | 80000 | Set the duration, in nanoseconds, that all OS runtime libraries calls must execute before backtraces are collected. |
|  | `--osrt-threshold` | < nanoseconds > | 1000 ns | Set the duration, in nanoseconds, that Operating System Runtime (osrt) APIs must execute before they are traced. Values significantly less than 1000 may cause significant overhead and result in extremely large result files. |
|  | `--python-backtrace` | cuda, none, false | none | Collect Python backtrace event when tracing the selected API’s trigger. This option is supported on Arm server (SBSA) platforms and x86 Linux targets. Note: the selected API tracing must be enabled. For example, `--cudabacktrace` must be set when using `--python-backtrace=cuda`. |
|  | `--python-sampling` | true, false | false | Collect Python backtrace sampling events. This option is supported on Arm server (SBSA) platforms, x86 Linux and Windows targets. Note: When profiling Python-only workflows, consider disabling the CPU sampling option to reduce overhead. |
|  | `--python-sampling-frequency` | 1 < integers < 2000 | 1000 | Specify the Python sampling frequency. The minimum supported frequency is 1Hz. The maximum supported frequency is 2KHz. This option is ignored if the `--python-sampling` option is set to false. |
|  | `--qnx-kernel-events` | class/event,event, class/event:mode, class:mode,help,none | none | Multiple values can be selected, separated by commas only (no spaces). See the `--qnx-kernel-events-mode` switch description for ‘:mode’ format. Use the `--qnx-kernel-events=help` switch to see the full list of values. Example: `--qnx-kernel-events=8/1:system:wide,_NTO_TRACE_THREAD:process:fast, \_NTO_TRACE_KERCALLENTER/\__KER_BAD,_NTO_TRACE_COMM,13`. Collect QNX kernel events. |
|  | `--qnx-kernel-events-mode` | system,process,fast,wide | system:fast | Values are separated by a colon (‘:’) only (no spaces). ‘system’ and ‘process’ cannot be specified at the same time. ‘fast’ and ‘wide’ cannot be specified at the same time. Please check the QNX documentation to determine when to select the ‘fast’ or ‘wide’ mode. Specify the default mode for QNX kernel events collection. |
|  | `--resolve-symbols` | true,false | true | Resolve symbols of captured samples and backtraces. |
|  | `--retain-etw-files` | true, false | false | Retain ETW files generated by the trace, merge and move the files to the output directory. |
|  | `--run-as` | < username > | none | Run the target application as the specified username. If not specified, the target application will be run by the same user as Nsight Systems. Requires root privileges. Available for Linux targets only. |
| -s | `--sample` | process-tree, system-wide, none | process-tree | Select how to collect CPU IP/backtrace samples. If ‘none’ is selected, CPU sampling is disabled. Depending on the platform, some values may require admin or root privileges. If a target application is launched, the default is ‘process-tree’, otherwise, the default is ‘none’. Note: ‘system-wide’ is not available on all platforms. Note: If set to ‘none’, CPU context switch data will still be collected unless the `--cpuctxsw` switch is set to ‘none’. |
|  | `--samples-per-backtrace` | integer <= 32 | 1 | The number of CPU IP samples collected for every CPU IP/backtrace sample collected. For example, if set to 4, on the fourth CPU IP sample collected, a backtrace will also be collected. Lower values increase the amount of data collected. Higher values can reduce collection overhead and reduce the number of CPU IP samples dropped. If DWARF backtraces are collected, the default is 4, otherwise the default is 1. This option is not available on Nsight Systems Embedded Platforms Edition or on non-Linux targets. |
|  | `--sampling-frequency` | 100 < integers < 8000 | 1000 | Specify the sampling/backtracing frequency. The minimum supported frequency is 100 Hz. The maximum supported frequency is 8000 Hz. This option is supported only on QNX, Linux for Tegra, and Windows targets. |
|  | `--sampling-period` (Nsight Systems Embedded Platforms Edition) | integer | determined dynamically | The number of CPU Cycle events counted before a CPU instruction pointer (IP) sample is collected. If configured, backtraces may also be collected. The smaller the sampling period, the higher the sampling rate. Note that smaller sampling periods will increase overhead and significantly increase the size of the result file(s). Requires `--sampling-trigger=perf` switch. |
|  | `--sampling-period` (not Nsight Systems Embedded Platforms Edition) | integer | determined dynamically | The number of events counted before a CPU instruction pointer (IP) sample is collected. The event used to trigger the collection of a sample is determined dynamically. For example, on Intel based platforms, it will probably be “Reference Cycles” and on AMD platforms, “CPU Cycles”. If configured, backtraces may also be collected. The smaller the sampling period, the higher the sampling rate. Note that smaller sampling periods will increase overhead and significantly increase the size of the result file(s). This option is available only on Linux targets. |
|  | `--sampling-trigger` | timer, sched, perf, cuda | timer,sched | Specify backtrace collection trigger. Multiple APIs can be selected, separated by commas only (no spaces). Available on Nsight Systems Embedded Platforms Edition targets only. |
|  | `--session` | session identifier | none | Launch the application in the indicated session. The option argument must represent a valid session name or ID as reported by `nsys sessions list`. Any `%q{ENV_VAR}` pattern will be substituted with the value of the environment variable. Any `%h` pattern will be substituted with the hostname of the system. Any `%%` pattern will be substituted with `%`. |
|  | `--session-new` | [a-Z][0-9,a-Z,spaces] | profile-<id>-<application> | Name the session created by the command. Name must start with an alphabetical character followed by printable or space characters. Any `%q{ENV_VAR}` pattern will be substituted with the value of the environment variable. Any `%h` pattern will be substituted with the hostname of the system. Any `%%` pattern will be substituted with `%`. |
| -w | `--show-output` | true, false | true | If true, send target process’s stdout and stderr streams to both the console and stdout/stderr files which are added to the report file. If false, only send target process stdout and stderr streams to the stdout/stderr files which are added to the report file. |
| -t | `--trace` | cuda, nvtx, cublas, cublas-verbose, cusparse, cusparse-verbose, cudnn, cudla, cudla-verbose, cusolver, cusolver-verbose, opengl, opengl-annotations, openacc, openmp, osrt, mpi, nvvideo, vulkan, vulkan-annotations, dx11, dx11-annotations, dx12, dx12-annotations, openxr, openxr-annotations, oshmem, ucx, wddm, tegra-accelerators, python-gil, none | cuda, opengl, nvtx, osrt | Select the API(s) to be traced. The osrt switch controls the OS runtime libraries tracing. Multiple APIs can be selected, separated by commas only (no spaces). Since OpenACC and cuXXX APIs are tightly linked with CUDA, selecting one of those APIs will automatically enable CUDA tracing. cublas, cudla, cusparse and cusolver all have XXX-verbose options available. Reflex SDK latency markers will be automatically collected when DX or vulkan API trace is enabled. See information on `--mpi-impl` option below if mpi is selected. If ‘<api>-annotations’ is selected, the corresponding API will also be traced. If the none option is selected, no APIs are traced and no other API can be selected. Note: cuddn is not available on Windows target. |
|  | `--trace-fork-before-exec` | true, false | false | If true, trace any child process after fork and before they call one of the exec functions. Beware, tracing in this interval relies on undefined behavior and might cause your application to crash or deadlock. Note: This option is only available on Linux target platforms. |
|  | `--vulkan-gpu-workload` | true, false, individual, batch, none | individual | If individual or true, trace each Vulkan workload’s GPU activity individually. If batch, trace Vulkan workloads’ GPU activity in vkQueueSubmit call batches. If none or false, do not trace Vulkan workloads’ GPU activity. Note that this switch is applicable only when `--trace=vulkan` is specified. This option is not supported on QNX. |
|  | `--wait` | primary,all | all | If primary, the CLI will wait on the application process termination. If all, the CLI will additionally wait on re-parented processes created by the application. |
|  | `--wddm-additional-events` | true, false | true | If true, collect additional range of ETW events, including context status, allocations, sync wait and signal events, etc. Note that this switch is applicable only when `--trace=wddm` is specified. This option is only supported on Windows targets. |
|  | `--wddm-backtraces` | true, false | false | If true, collect backtraces of WDDM events. Disabling this data collection can reduce overhead for certain target applications. Note that this switch is applicable only when `--trace=wddm` is specified. This option is only supported on Windows targets. |

<a id="cli-sessions-command-switch-subcommands"></a>
### CLI Sessions Command Switch Subcommands

After choosing the `sessions` command switch, the following subcommands are available. Usage:

```
nsys [global-options] sessions [subcommand]
```

| Subcommand | Description |
| --- | --- |
| list | List all active sessions including ID, name, and state information |

<a id="cli-sessions-list-command-switch-options"></a>
#### CLI Sessions List Command Switch Options

After choosing the `sessions list` command switch, the following options are available. Usage:

```
nsys [global-options] sessions list [options]
```

| Short | Long | Possible Parameters | Default | Switch Description |
| --- | --- | --- | --- | --- |
|  | `--help` | <tag> | none | Print the help message. The option can take one optional argument that will be used as a tag. If a tag is provided, only options relevant to the tag will be printed. |
| -p | `--show-header` | true, false | true | Controls whether a header should appear in the output. |

<a id="cli-shutdown-command-switch-options"></a>
### CLI Shutdown Command Switch Options

After choosing the `shutdown` command switch, the following options are available. Usage:

```
nsys [global-options] shutdown [options]
```

| Short | Long | Possible Parameters | Default | Switch Description |
| --- | --- | --- | --- | --- |
|  | `--help` | <tag> | none | Print the help message. The option can take one optional argument that will be used as a tag. If a tag is provided, only options relevant to the tag will be printed. |
|  | `--kill` | On Linux: one, sigkill, sigterm, signal number  On Windows: true, false | On Linux: sigterm  On Windows: true | Send signal to the target application’s process group when shutting down session. |
|  | `--session` | session identifier | none | Shutdown the indicated session. The option argument must represent a valid session name or ID as reported by `nsys sessions list`. Any `%q{ENV_VAR}` pattern will be substituted with the value of the environment variable. Any `%h` pattern will be substituted with the hostname of the system. Any `%%` pattern will be substituted with `%`. |

<a id="cli-start-command-switch-options"></a>
### CLI Start Command Switch Options

After choosing the `start` command switch, the following options are available. Usage:

```
nsys [global-options] start [options]
```

| Short | Long | Possible Parameters | Default | Switch Description |
| --- | --- | --- | --- | --- |
|  | `--accelerator-trace` | none,tegra-accelerators | none | Collect other accelerators workload trace from the hardware engine units. Available in Nsight Systems Embedded Platforms Edition only. |
| -b | `--backtrace` | auto,fp,lbr,dwarf,none |  | Select the backtrace method to use while sampling. The option ‘lbr’ uses Intel(c) Corporation’s Last Branch Record registers, available only with Intel(c) CPUs codenamed Haswell and later. The option ‘fp’ is frame pointer and assumes that frame pointers were enabled during compilation. The option ‘dwarf’ uses DWARF’s CFI (Call Frame Information). Setting the value to ‘none’ can reduce collection overhead. |
| -c | `--capture-range` | none, cudaProfilerApi, hotkey, nvtx | none | When `--capture-range` is used, profiling will start only when appropriate start API or hotkey is invoked. If `--capture-range` is set to none, start/stop API calls and hotkeys will be ignored. Note: Hotkey works for graphic applications only. |
|  | `--capture-range-end` | none, stop, stop-shutdown, repeat[:N], repeat-shutdown:N | stop-shutdown | Specify the desired behavior when a capture range ends. Applicable only when used along with `--capture-range` option. If `none`, capture range end will be ignored. If `stop`, collection will stop at capture range end. Any subsequent capture ranges will be ignored. Target app will continue running. If `stop-shutdown`, collection will stop at capture range end and session will be shutdown. If `repeat[:N]`, collection will stop at capture range end and subsequent capture ranges will trigger more collections. Use the optional `:N` to specify max number of capture ranges to be honored. Any subsequent capture ranges will be ignored once N capture ranges are collected. If `repeat-shutdown:N`, same behavior as `repeat:N` but session will be shutdown after N ranges. For `stop-shutdown` and `repeat-shutdown:N`, as always, use `--kill` option to specify whether target app should be terminated when shutting down session. |
|  | `--cpu-core-events` (not Nsight Systems Embedded Platforms Edition ) | ‘help’ or the end users selected events in the format ‘x,y’ | ‘2’ i.e. Instructions Retired | Select the CPU Core events to sample. Use the `--cpu-core-events=help` switch to see the full list of events and the number of events that can be collected simultaneously. Multiple values can be selected, separated by commas only (no spaces). Use the `--event-sample` switch to enable. |
|  | `--cpuctxsw` | process-tree, system-wide, none | process-tree | Trace OS thread scheduling activity. Select ‘none’ to disable tracing CPU context switches. Depending on the platform, some values may require admin or root privileges. Note: if the `--sample` switch is set to a value other than ‘none’, the `--cpuctxsw` setting is hardcoded to the same value as the `--sample` switch. If `--sample=none` and a target application is launched, the default is ‘process-tree’, otherwise the default is ‘none’. Requires `--sampling-trigger=perf` switch in Nsight Systems Embedded Platforms Edition |
|  | `--el1-sampling` | true, false | false | Enable EL1 sampling. Available in Nsight Systems Embedded Platforms Edition only. |
|  | `--el1-sampling-config` | < filepath config.json > | none | EL1 sampling config. Available in Nsight Systems Embedded Platforms Edition only. |
|  | `--etw-provider` | “<name>,<guid>”, or path to JSON file | none | Add custom ETW trace provider(s). If you want to specify more attributes than Name and GUID, provide a JSON configuration file as as outlined below. This switch can be used multiple times to add multiple providers. Note: Only available for Windows targets. |
|  | `--event-sample` | system-wide, none | none | Use the `--cpu-core-events=help` and the `--os-events=help` switches to see the full list of events. If event sampling is enabled and no events are selected, the CPU Core event ‘Instructions Retired’ is selected by default. Not available on Nsight Systems Embedded Platforms Edition. |
|  | `--event-sampling-frequency` | Integers from 1 to 20 Hz | 3 | The sampling frequency used to collect event counts. Minimum event sampling frequency is 1 Hz. Maximum event sampling frequency is 20 Hz. Not available in Nsight Systems Embedded Platforms Edition. |
|  | `--export` | arrow, hdf, json, sqlite, text, none | none | Create additional output file(s) based on the data collected. This option can be given more than once. WARNING: If the collection captures a large amount of data, creating the export file may take several minutes to complete. |
|  | `--flush-on-cudaprofilerstop` | true, false | true | If set to true, any call to cudaProfilerStop() will cause the CUDA trace buffers to be flushed. Note that the CUDA trace buffers will be flushed when the collection ends, irrespective of the value of this switch. |
| -f | `--force-overwrite` | true, false | false | If true, overwrite all existing result files with same output filename (.nsys-rep, .arrows, .h5, .json, .sqlite, .txt). |
|  | `--ftrace` |  |  | Collect ftrace events. Argument should list events to collect as: subsystem1/event1,subsystem2/event2. Requires root. No ftrace events are collected by default. |
|  | `--ftrace-keep-user-config` |  |  | Skip initial ftrace setup and collect already configured events. Default resets the ftrace configuration. |
|  | `--gpu-metrics-device` | GPU ID, help, all, none | none | Collect GPU Metrics from specified devices. Determine GPU IDs by using `--gpu-metrics-device=help` switch. |
|  | `--gpu-metrics-frequency` | integer | 10000 | Specify GPU Metrics sampling frequency. Minimum supported frequency is 10 (Hz). Maximum supported frequency is 200000 (Hz). |
|  | `--gpu-metrics-set` | alias, file:<file name> | see description | Specify metric set for GPU Metrics. The argument must be one of the aliases reported by `--gpu-metrics-set=help` switch, or a path to a metric config file prefixed by `file:`. The default is the first metric set that supports all selected GPUs. |
|  | `--gpu-video-device` | help, <id1,id2,…>, all, none | none | Analyze video devices. `--help` gives a list of supported devices, reason for unsupported devices and IDs. `<id1,id2,...>` turns on the feature for the specified devices only. |
|  | `--gpuctxsw` | true,false | false | Trace GPU context switches. Note that this requires driver r435.17 or later and root permission. |
|  | `--help` | <tag> | none | Print the help message. The option can take one optional argument that will be used as a tag. If a tag is provided, only options relevant to the tag will be printed. |
|  | `--ib-net-info-devices` | <NIC names> | none | A comma-separated list of NIC names. The NICs which `ibdiagnet` will use for networks discovery. This option creates the ibdiagnet files to be used for collecting network information. Example value: ‘mlx5\_0,mlx5\_1’. If the `--ib-net-info-output` option is set then Nsight Systems will store the network information at that path. Otherwise it will be created at a temporary path and will be discarded after processing. If more than one NIC was specified, only the last network information file will be saved. Note that this option should not be used together with the `--ib-net-info-files` option. |
|  | `--ib-net-info-files` | <file paths> | none | A comma-separated list of file paths. Paths of an existing ibdiagnet db\_csv files, containing networks information data. Nsight Systems will read the networks information from these files. Don’t use `~` alias within the path. Note that this option should not be used together with the `--ib-net-info-devices` option. |
|  | `--ib-net-info-output` | <directory path> | none | Sets the path of a directory into which ibdiagnet network discovery data will be written. Use this option together with the `--ib-net-info-devices` option. Don’t use `~` alias within the path. |
|  | `--ib-switch-congestion-device` | <IB switch GUIDs> | none | A comma-separated list of InfiniBand switch GUIDs. Collect InfiniBand switch congestion events from switches identified by the specified GUIDs. This switch can be used multiple times. System scope. Use the –ib-switch-congestion-nic-device, –ib-switch-congestion-percent, and –ib-switch-congestion-threshold-high switches to further control how congestion events are collected. |
|  | `--ib-switch-congestion-nic-device` | <NIC name> | none | The name of the NIC (HCA) through which InfiniBand switches will be accessed. By default, the first active NIC will be used. One way to find a NIC’s name is via the ibnetdiscover –Hca\_list | grep “$(hostname)” command. Example usage: –ib-switch-congestion-nic-device=mlx5\_3 |
|  | `--ib-switch-congestion-percent` | 1 <= integer <= 100 | 50 | Percent of InfiniBand switch congestion events to be collected. This option enables reducing the network bandwidth consumed by reporting congestion events. |
|  | `--ib-switch-congestion-threshold-high` | 1 <= integer <= 1023 | 75 | High threshold percentage for InfiniBand switch egress port buffer size. Before a packet leaves an InfiniBand switch, it is stored at an egress port buffer. The buffer’s size is checked and if it exceeds the given threshold percentage, a congestion event is reported. The percentage can be greater than 100. |
|  | `--isr` | true, false | false | Trace Interrupt Service Routines (ISRs) and Deferred Procedure Calls (DPCs). Requires administrative privileges. Available only on Windows devices. |
|  | `--nic-metrics` | true, false | false | Collect metrics from supported NIC/HCA devices. System scope. Not available on Nsight Systems Embedded Platforms Edition. |
|  | `--os-events` | ‘help’ or the end users selected events in the format ‘x,y’ |  | Select the OS events to sample. Use the `--os-events=help` switch to see the full list of events. Multiple values can be selected, separated by commas only (no spaces). Use the `--event-sample` switch to enable. Not available on Nsight Systems Embedded Platforms Edition. |
| -o | `--output` | < filename > | report# | Set report file name. Any %q{ENV\_VAR} pattern in the filename will be substituted with the value of the environment variable. Any %h pattern in the filename will be substituted with the hostname of the system. Any %p pattern in the filename will be substituted with the PID of the target process or the PID of the root process if there is a process tree. Any %% pattern in the filename will be substituted with %. Default is report#.{nsys-rep,sqlite,h5,txt,arrows,json} in the working directory. |
|  | `--process-scope` | main, process-tree, system-wide | main | Select which process(es) to trace. Available in Nsight Systems Embedded Platforms Edition only. Nsight Systems Workstation Edition will always trace system-wide in this version of the tool. |
|  | `--retain-etw-files` | true, false | false | Retain ETW files generated by the trace, merge and move the files to the output directory. |
| -s | `--sample` | process-tree, system-wide, none | process-tree | Select how to collect CPU IP/backtrace samples. If ‘none’ is selected, CPU sampling is disabled. Depending on the platform, some values may require admin or root privileges. If a target application is launched, the default is ‘process-tree’, otherwise, the default is ‘none’. Note: ‘system-wide’ is not available on all platforms. Note: If set to ‘none’, CPU context switch data will still be collected unless the `--cpuctxsw` switch is set to ‘none’. |
|  | `--samples-per-backtrace` | integer <= 32 | 1 | The number of CPU IP samples collected for every CPU IP/backtrace sample collected. For example, if set to 4, on the fourth CPU IP sample collected, a backtrace will also be collected. Lower values increase the amount of data collected. Higher values can reduce collection overhead and reduce the number of CPU IP samples dropped. If DWARF backtraces are collected, the default is 4, otherwise the default is 1. This option is not available on Nsight Systems Embedded Platforms Edition or on non-Linux targets. |
|  | `--sampling-frequency` | 100 < integers < 8000 | 1000 | Specify the sampling/backtracing frequency. The minimum supported frequency is 100 Hz. The maximum supported frequency is 8000 Hz. This option is supported only on QNX, Linux for Tegra, and Windows targets. |
|  | `--sampling-period` (Nsight Systems Embedded Platforms Edition) | integer | determined dynamically | The number of CPU Cycle events counted before a CPU instruction pointer (IP) sample is collected. If configured, backtraces may also be collected. The smaller the sampling period, the higher the sampling rate. Note that smaller sampling periods will increase overhead and significantly increase the size of the result file(s). Requires `--sampling-trigger=perf` switch. |
|  | `--sampling-period` (not Nsight Systems Embedded Platforms Edition) | integer | determined dynamically | The number of events counted before a CPU instruction pointer (IP) sample is collected. The event used to trigger the collection of a sample is determined dynamically. For example, on Intel based platforms, it will probably be “Reference Cycles” and on AMD platforms, “CPU Cycles”. If configured, backtraces may also be collected. The smaller the sampling period, the higher the sampling rate. Note that smaller sampling periods will increase overhead and significantly increase the size of the result file(s). This option is available only on Linux targets. |
|  | `--sampling-trigger` | timer, sched, perf, cuda | timer,sched | Specify backtrace collection trigger. Multiple APIs can be selected, separated by commas only (no spaces). Available on Nsight Systems Embedded Platforms Edition targets only. |
|  | `--session-new` | [a-Z][0-9,a-Z,spaces] | profile-<id>-<application> | Name the session created by the command. Name must start with an alphabetical character followed by printable or space characters. Any `%q{ENV_VAR}` pattern will be substituted with the value of the environment variable. Any `%h` pattern will be substituted with the hostname of the system. Any `%%` pattern will be substituted with `%`. |
| -w | `--show-output` | true, false | true | If true, send target process’s stdout and stderr streams to both the console and stdout/stderr files which are added to the report file. If false, only send target process stdout and stderr streams to the stdout/stderr files which are added to the report file. |
|  | `--soc-metrics` | true,false | false | Collect SOC Metrics. Available in Nsight Systems Embedded Platforms Edition only. |
|  | `--soc-metrics-frequency` | integer | 10000 | Specify SOC Metrics sampling frequency. Minimum supported frequency is ‘100’ (Hz). Maximum supported frequency is ‘1000000’ (Hz). Available in Nsight Systems Embedded Platforms Edition only. |
|  | `--soc-metrics-set` | alias, file:<file name> | see description | Specify metric set for SOC Metrics. The argument must be one of the aliases reported by `--soc-metrics-set=help` switch, or a path to a metric config file prefixed by `file:`. Available in Nsight Systems Embedded Platforms Edition only. |
|  | `--stats` | true, false | false | Generate summary statistics after the collection. WARNING: When set to true, an SQLite database will be created after the collection. If the collection captures a large amount of data, creating the database file may take several minutes to complete. |
| -x | `--stop-on-exit` | true, false | true | If true, stop collecting automatically when the launched process has exited or when the duration expires - whichever occurs first. If false, duration must be set and the collection stops only when the duration expires. Nsight Systems does not officially support runs longer than 5 minutes. |
|  | `--vsync` | true, false | false | Collect vsync events. If collection of vsync events is enabled, display/display\_scanline ftrace events will also be captured. Available in Nsight Systems Embedded Platforms Edition only. |
|  | `--xhv-trace` | < filepath pct.json > | none | Collect hypervisor trace. Available in Nsight Systems Embedded Platforms Edition only. |
|  | `--xhv-trace-events` | all, none, core, sched, irq, trap | all | Available in Nsight Systems Embedded Platforms Edition only. |

<a id="cli-stats-command-switch-options"></a>
### CLI Stats Command Switch Options

The `nsys stats` command generates a series of summary or trace reports.
These reports can be output to the console, or to individual files, or piped to
external processes. Reports can be rendered in a variety of different output
formats, from human readable columns of text, to formats more appropriate for
data exchange, such as CSV.

Reports are generated from an SQLite export of a .nsys-rep file. If a .nsys-rep
file is specified, Nsight Systems will look for an accompanying SQLite file and
use it. If no SQLite file exists, one will be exported and created.

Individual reports are generated by calling out to scripts that read data from
the SQLite file and return their report data in CSV format. Nsight Systems
ingests this data and formats it as requested, then displays the data to the
console, writes it to a file, or pipes it to an external process. Adding new
reports is as simple as writing a script that can read the SQLite file and
generate the required CSV output. See the shipped scripts as an example. Both
reports and formatters may take arguments to tweak their processing. For details
on shipped scripts and formatters, see **Report Scripts** topic.

Reports are processed using a three-tuple that consists of 1) the requested
report (and any arguments), 2) the presentation format (and any arguments), and
3) the output (filename, console, or external process). The first report
specified uses the first format specified, and is presented via the first output
specified. The second report uses the second format for the second output, and
so forth. If more reports are specified than formats or outputs, the format
and/or output list is expanded to match the number of provided reports by
repeating the last specified element of the list (or the default, if nothing was
specified).

`nsys stats` is a very powerful command and can handle complex argument
structures, please see the topic below on Example Stats Command Sequences.

After choosing the `stats` command switch, the following options are
available. Usage:

`nsys [global-options] stats [options] [input-file]`

| Short | Long | Possible Parameters | Default | Switch Description |
| --- | --- | --- | --- | --- |
|  | `--help` | <tag> | none | Print the help message. The option can take one optional argument that will be used as a tag. If a tag is provided, only options relevant to the tag will be printed. |
| -f | `--format` | column, table, csv, tsv, json, hdoc, htable, . |  | Specify the output format. The special name “.” indicates the default format for the given output. The default format for console is column, while files and process outputs default to csv. This option may be used multiple times. Multiple formats may also be specified using a comma-separated list (<name[:args…][,name[:args…]…]>). See **Report Scripts** for options available with each format. |
|  | `--force-export` | true, false | false | Force a re-export of the SQLite file from the specified .nsys-rep file, even if an SQLite file already exists. |
|  | `--force-overwrite` | true, false | false | Overwrite any existing report file(s). |
|  | `--help-formats` | <format\_name>, ALL, [none] | none | With no argument, give a summary of the available output formats. If a format name is given, a more detailed explanation of that format is displayed. If `ALL` is given, a more detailed explanation of all available formats is displayed. |
|  | `--help-reports` | <report\_name>, ALL, [none] | none | With no argument, list a summary of the available summary and trace reports. If a report name is given, a more detailed explanation of the report is displayed. If `ALL` is given, a more detailed explanation of all available reports is displayed. |
| -o | `--output` | -, @<command>, <basename>, . | `-` | Specify the output mechanism. There are three output mechanisms: print to console, output to file, or output to command. This option may be used multiple times. Multiple outputs may also be specified using a comma-separated list. If the given output name is “-”, the output will be displayed on the console. If the output name starts with “@”, the output designates a command to run. The nsys command will be executed and the analysis output will be piped into the command. Any other output is assumed to be the base path and name for a file. If a file basename is given, the filename used will be: <basename>\_<analysis&args>.<output\_format>. The default base (including path) is the name of the SQLite file (as derived from the input file or `--sqlite` option), minus the extension. The output “.” can be used to indicate the analysis should be output to a file, and the default basename should be used. To write one or more analysis outputs to files using the default basename, use the option: `--output`. If the output starts with “@”, the nsys command output is piped to the given command. The command is run, and the output is piped to the command’s stdin (standard-input). The command’s stdout and stderr remain attached to the console, so any output will be displayed directly to the console. Be aware there are some limitations in how the command string is parsed. No shell expansions (including \*, ?, [], and ~) are supported. The command cannot be piped to another command, nor redirected to a file using shell syntax. The command and command arguments are split on whitespace, and no quotes (within the command syntax) are supported. For commands that require complex command line syntax, it is suggested that the command be put in a shell script file, and that be designated as the output command. |
| -q | `--quiet` |  |  | Do not display verbose messages, only display errors. |
| -r | `--report` | See **Report Scripts** |  | Specify the report(s) to generate, including any arguments. This option may be used multiple times. Multiple reports may also be specified using a comma-separated list (<name[:args…][,name[:args…]…]>). If no reports are specified, the following will be used as the default report set: nvtx\_sum, osrt\_sum, cuda\_api\_sum, cuda\_gpu\_kern\_sum, cuda\_gpu\_mem\_time\_sum, cuda\_gpu\_mem\_size\_sum, openmp\_sum, opengl\_khr\_range\_sum, opengl\_khr\_gpu\_range\_sum, vulkan\_marker\_sum, vulkan\_gpu\_marker\_sum, dx11\_pix\_sum, dx12\_gpu\_marker\_sum, dx12\_pix\_sum, wddm\_queue\_sum, um\_sum, um\_total\_sum, um\_cpu\_page\_faults\_sum, openacc\_sum. See **Report Scripts** section for details about existing built-in scripts and how to make your own. |
|  | `--report-dir` | <path> |  | Add a directory to the path used to find report scripts. This is usually only needed if you have one or more directories with personal scripts. This option may be used multiple times. Each use adds a new directory to the end of the path. A search path can also be defined using the environment variable “NSYS\_STATS\_REPORT\_PATH”. Directories added this way will be added after the application flags. The last two entries in the path will always be the current working directory, followed by the directory containing the shipped `nsys` reports. |
|  | `--sqlite` | <file.sqlite> |  | Specify the SQLite export filename. If this file exists, it will be used. If this file doesn’t exist (or if `--force-export` was given) this file will be created from the specified .nsys-rep file before processing. This option cannot be used if the specified input file is also an SQLite file. |
|  | `--timeunit` | nsec, nanoseconds, usec, microseconds, msec, milliseconds, seconds | nanoseconds | Set basic unit of time. The argument of the switch is matched by using the longest prefix matching. Meaning that it is not necessary to write a whole word as the switch argument. It is similar to passing a “:time=<unit>” argument to every formatter, although the formatter uses more strict naming conventions. See `nsys stats --help-formats column` for more detailed information on unit conversion. |

<a id="cli-status-command-switch-options"></a>
### CLI Status Command Switch Options

The `nsys status` command returns the current state of the CLI. After choosing the `status` command switch, the following options are available. Usage:

```
nsys [global-options] status [options]
```

| Short | Long | Possible Parameters | Default | Switch Description |
| --- | --- | --- | --- | --- |
|  | `--all` |  |  | Prints information for all the available profiling environments. |
| -e | `--environment` |  |  | Returns information about the system regarding suitability of the profiling environment. |
|  | `--help` | <tag> | none | Print the help message. The option can take one optional argument that will be used as a tag. If a tag is provided, only options relevant to the tag will be printed. |
| -n | `--network` |  |  | Returns information about the system regarding suitability of the network profiling environment. |
|  | `--session` | session identifier | none | Print the status of the indicated session. The option argument must represent a valid session name or ID as reported by `nsys sessions list`. Any `%q{ENV_VAR}` pattern will be substituted with the value of the environment variable. Any `%h` pattern will be substituted with the hostname of the system. Any `%%` pattern will be substituted with `%`. |

<a id="cli-stop-command-switch-options"></a>
### CLI Stop Command Switch Options

After choosing the `stop` command switch, the following options are available. Usage:

```
nsys [global-options] stop [options]
```

| Short | Long | Possible Parameters | Default | Switch Description |
| --- | --- | --- | --- | --- |
|  | `--help` | <tag> | none | Print the help message. The option can take one optional argument that will be used as a tag. If a tag is provided, only options relevant to the tag will be printed. |
|  | `--session` | session identifier | none | Stop the indicated session. The option argument must represent a valid session name or ID as reported by `nsys sessions list`. Any `%q{ENV_VAR}` pattern will be substituted with the value of the environment variable. Any `%h` pattern will be substituted with the hostname of the system. Any `%%` pattern will be substituted with `%`. |

<a id="example-single-command-lines"></a>
## Example Single Command Lines

**Version Information**

```
nsys -v
```

Effect: Prints tool version information to the screen.

**Run with elevated privilege**

```
sudo nsys profile <app>
```

Effect: Nsight Systems CLI (and target application) will run with elevated privilege. This is necessary for some features, such as FTrace or system-wide CPU sampling. If you don’t want the target application to be elevated, use `--run-as` option.

**Default analysis run**

```
nsys profile <application>
    [application-arguments]
```

Effect: Launch the application using the given arguments. Start collecting immediately and end collection when the application stops. Trace CUDA, OpenGL, NVTX, and OS runtime libraries APIs. Collect CPU sampling information and thread scheduling information. With Nsight Systems Embedded Platforms Edition this will only analysis the single process. With Nsight Systems Workstation Edition this will trace the process tree. Generate the report#.nsys-rep file in the default location, incrementing the report number if needed to avoid overwriting any existing output files.

**Limited trace only run**

```
nsys profile --trace=cuda,nvtx -d 20
    --sample=none --cpuctxsw=none -o my_test <application>
    [application-arguments]
```

Effect: Launch the application using the given arguments. Start collecting immediately and end collection after 20 seconds or when the application ends. Trace CUDA and NVTX APIs. Do not collect CPU sampling information or thread scheduling information. Profile any child processes. Generate the output file as my\_test.nsys-rep in the current working directory.

**Delayed start run**

```
nsys profile -e TEST_ONLY=0 -y 20
    <application> [application-arguments]
```

Effect: Set environment variable TEST\_ONLY=0. Launch the application using the given arguments. Start collecting after 20 seconds and end collection at application exit. Trace CUDA, OpenGL, NVTX, and OS runtime libraries APIs. Collect CPU sampling and thread schedule information. Profile any child processes. Generate the report#.nsys-rep file in the default location, incrementing if needed to avoid overwriting any existing output files.

**Collect ftrace events**

```
nsys profile --ftrace=drm/drm_vblank_event
    -d 20
```

Effect: Collect ftrace `drm_vblank_event` events for 20 seconds. Generate the report#.nsys-rep file in the current working directory. Note that ftrace event collection requires running as root. To get a list of ftrace events available from the kernel, run the following:

```
sudo cat /sys/kernel/debug/tracing/available_events
```

**Run GPU metric sampling on one TU10x**

```
nsys profile --gpu-metrics-device=0
    --gpu-metrics-set=tu10x-gfxt <application>
```

Effect: Launch application. Collect default options and GPU metrics for the first GPU (a TU10x), using the tu10x-gfxt metric set at the default frequency (10 kHz). Profile any child processes. Generate the report#.nsys-rep file in the default location, incrementing if needed to avoid overwriting any existing output files.

**Run GPU metric sampling on all GPUs at a set frequency**

```
nsys profile --gpu-metrics-device=all
    --gpu-metrics-frequency=20000 <application>
```

Effect: Launch application. Collect default options and GPU metrics for all available GPUs using the first suitable metric set for each and sampling at 20 kHz. Profile any child processes. Generate the report#.nsys-rep file in the default location, incrementing if needed to avoid overwriting any existing output files.

**Collect CPU IP/backtrace and CPU context switch**

```
nsys profile --sample=system-wide --duration=5
```

Effect: Collects both CPU IP/backtrace samples using the default backtrace mechanism and traces CPU context switch activity for the whole system for 5 seconds. Note that it requires root permission to run. No hardware or OS events are sampled. Post processing of this collection will take longer due to the large number of symbols to be resolved caused by system-wide sampling.

**Get list of available CPU core events**

```
nsys profile --cpu-core-events=help
```

Effect: Lists the CPU events that can be sampled and the maximum number of CPU events that can be sampled concurrently.

**Collect system-wide CPU events and trace application**

```
nsys profile --event-sample=system-wide
    --cpu-core-events='1,2' --event-sampling-frequency=5 <app> [app args]
```

Effect:Collects CPU IP/backtrace samples using the default backtrace mechanism, traces CPU context switch activity, and samples each CPU’s “CPU Cycles” and “Instructions Retired” event every 200 ms for the whole system. Note that it requires root permission to run. Note that CUDA, NVTX, OpenGL, and OSRT within the app launched by Nsight Systems are traced by default while using this command. Post processing of this collection will take longer due to the large number of symbols to be resolved caused by system-wide sampling.

**Collect custom ETW trace using configuration file**

```
nsys profile --etw-provider=file.JSON
```

Effect: Configure custom ETW collectors using the contents of file.JSON. Collect data for 20 seconds. Generate the report#.nsys-rep file in the current working directory.

A template JSON configuration file is located at in the Nsight Systems installation directory as \target-windows-x64\etw\_providers\_template.json. This path will show up automatically if you call

```
nsys profile --help
```

The **level** attribute can only be set to one of the following:

* TRACE\_LEVEL\_CRITICAL
* TRACE\_LEVEL\_ERROR
* TRACE\_LEVEL\_WARNING
* TRACE\_LEVEL\_INFORMATION
* TRACE\_LEVEL\_VERBOSE

The **flags** attribute can only be set to one or more of the following:

* EVENT\_TRACE\_FLAG\_ALPC
* EVENT\_TRACE\_FLAG\_CSWITCH
* EVENT\_TRACE\_FLAG\_DBGPRINT
* EVENT\_TRACE\_FLAG\_DISK\_FILE\_IO
* EVENT\_TRACE\_FLAG\_DISK\_IO
* EVENT\_TRACE\_FLAG\_DISK\_IO\_INIT
* EVENT\_TRACE\_FLAG\_DISPATCHER
* EVENT\_TRACE\_FLAG\_DPC
* EVENT\_TRACE\_FLAG\_DRIVER
* EVENT\_TRACE\_FLAG\_FILE\_IO
* EVENT\_TRACE\_FLAG\_FILE\_IO\_INIT
* EVENT\_TRACE\_FLAG\_IMAGE\_LOAD
* EVENT\_TRACE\_FLAG\_INTERRUPT
* EVENT\_TRACE\_FLAG\_JOB
* EVENT\_TRACE\_FLAG\_MEMORY\_HARD\_FAULTS
* EVENT\_TRACE\_FLAG\_MEMORY\_PAGE\_FAULTS
* EVENT\_TRACE\_FLAG\_NETWORK\_TCPIP
* EVENT\_TRACE\_FLAG\_NO\_SYSCONFIG
* EVENT\_TRACE\_FLAG\_PROCESS
* EVENT\_TRACE\_FLAG\_PROCESS\_COUNTERS
* EVENT\_TRACE\_FLAG\_PROFILE
* EVENT\_TRACE\_FLAG\_REGISTRY
* EVENT\_TRACE\_FLAG\_SPLIT\_IO
* EVENT\_TRACE\_FLAG\_SYSTEMCALL
* EVENT\_TRACE\_FLAG\_THREAD
* EVENT\_TRACE\_FLAG\_VAMAP
* EVENT\_TRACE\_FLAG\_VIRTUAL\_ALLOC

**Typical case: profile a Python script that uses CUDA**

```
nsys profile --trace=cuda,cudnn,cublas,osrt,nvtx
    --delay=60 python my_dnn_script.py
```

Effect: Launch a Python script and start profiling it 60 seconds after the launch, tracing CUDA, cuDNN, cuBLAS, OS runtime APIs, and NVTX as well as collecting thread schedule information.

**Typical case: profile an app that uses Vulkan**

```
nsys profile --trace=vulkan,osrt,nvtx
    --delay=60 ./myapp
```

Effect: Launch an app and start profiling it 60 seconds after the launch, tracing Vulkan, OS runtime APIs, and NVTX as well as collecting CPU sampling and thread schedule information.

<a id="example-interactive-cli-command-sequences"></a>
## Example Interactive CLI Command Sequences

**Collect from beginning of application, end manually**

```
nsys start --stop-on-exit=false
nsys launch --trace=cuda,nvtx --sample=none <application> [application-arguments]
nsys stop
```

Effect: Create interactive CLI process and set it up to begin collecting as soon as an application is launched. Launch the application, set up to allow tracing of CUDA and NVTX as well as collection of thread schedule information. Stop only when explicitly requested. Generate the report#.nsys-rep in the default location.

Note

If you start a collection and fail to stop the collection (or if you are allowing it to stop on exit, and the application runs for too long) your system’s storage space may be filled with collected data causing significant issues for the system. Nsight Systems will collect a different amount of data/sec depending on options, but in general Nsight Systems does not support runs of more than 5 minutes duration.

**Run application, begin collection manually, run until process ends**

```
nsys launch -w true <application> [application-arguments]
nsys start
```

Effect: Create interactive CLI and launch an application set up for default analysis. Send application output to the terminal. No data is collected until you manually start collection at area of interest. Profile until the application ends. Generate the report#.nsys-rep in the default location.

Note

If you launch an application and that application and any descendants exit before start is called Nsight Systems will create a fully formed .nsys-rep file containing no data.

**Run application, start/stop collection using cudaProfilerStart/Stop**

```
nsys start -c cudaProfilerApi
nsys launch -w true <application> [application-arguments]
```

Effect: Create interactive CLI process and set it up to begin collecting as soon as a cudaProfileStart() is detected. Launch application for default analysis, sending application output to the terminal. Stop collection at next call to cudaProfilerStop, when the user calls `nsys stop`, or when the root process terminates. Generate the report#.nsys-rep in the default location.

Note

If you call `nsys launch` before `nsys start -c cudaProfilerApi` and the code contains a large number of short duration cudaProfilerStart/Stop pairs, Nsight Systems may be unable to process them correctly, causing a fault. This will be corrected in a future version.

Note

Use the Nsight Systems CLI option `--capture-range-end-repeat` to capture a separate report file for each capture range defined by calls to cudaProfilerStart/Stop.

**Run application, start/stop collection using NVTX**

```
nsys start -c nvtx
nsys launch -w true -p MESSAGE@DOMAIN <application> [application-arguments]
```

Effect: Create interactive CLI process and set it up to begin collecting as soon as an NVTX range with given message in given domain (capture range) is opened. Launch application for default analysis, sending application output to the terminal. Stop collection when all capture ranges are closed, when the user calls `nsys stop`, or when the root process terminates. Generate the report#.nsys-rep in the default location.

Note

The Nsight Systems CLI only triggers the profiling session for the first capture range.

NVTX capture range can be specified:

* Message@Domain: All ranges with given message in given domain are capture ranges. For example:

  ```
  nsys launch -w true -p profiler@service ./app
  ```

  This would make the profiling start when the first range with message “profiler” is opened in domain “service”.
* Message@\*: All ranges with given message in all domains are capture ranges. For example:

  ```
  nsys launch -w true -p profiler@* ./app
  ```

  This would make the profiling start when the first range with message “profiler” is opened in any domain.
* Message: All ranges with given message in default domain are capture ranges. For example:

  ```
  nsys launch -w true -p profiler ./app
  ```

  This would make the profiling start when the first range with message “profiler” is opened in the default domain.
* By default only messages, provided by NVTX registered strings are considered to avoid additional overhead. To enable non-registered strings check please launch your application with `NSYS_NVTX_PROFILER_REGISTER_ONLY=0` environment:

  ```
  nsys launch -w true -p profiler@service -e NSYS_NVTX_PROFILER_REGISTER_ONLY=0 ./app
  ```

Note

The separator ‘@’ can be escaped with backslash ‘\’. If multiple separators without escape character are specified, only the last one is applied, all others are discarded.

**Run application, start/stop collection multiple times**

The interactive CLI supports multiple sequential collections per launch.

```
nsys launch <application> [application-arguments]
nsys start
nsys stop
nsys start
nsys stop
nsys shutdown --kill sigkill
```

Effect: Create interactive CLI and launch an application set up for default analysis. Send application output to the terminal. No data is collected until the start command is executed. Collect data from start until stop requested, generate report#.qstrm in the current working directory. Collect data from second start until the second stop request, generate report#.nsys-rep (incremented by one) in the current working directory. Shutdown the interactive CLI and send sigkill to the target application’s process group.

Note

Calling `nsys cancel` after `nsys start` will cancel the collection without generating a report.

<a id="example-stats-command-sequences"></a>
## Example Stats Command Sequences

**Display default statistics**

`nsys stats report1.nsys-rep`

Effect: Export an SQLite file named report1.sqlite from report1.nsys-rep (assuming it does not already exist). Print the default reports in column format to the console.

Note: The following two command sequences should present very similar information:

`nsys profile --stats=true <application>`

or

`nsys profile <application>`

`nsys stats report1.nsys-rep`

**Display specific data from a report**

`nsys stats --report cuda_gpu_trace report1.nsys-rep`

Effect: Export an SQLite file named report1.sqlite from report1.nsys-rep (assuming it does not already exist). Print the report generated by the `cuda_gpu_trace` script to the console in column format.

**Generate multiple reports, in multiple formats, output multiple places**

`nsys stats --report cuda_gpu_trace --report cuda_gpu_kern_sum --report cuda_api_sum --format csv,column --output .,- report1.nsys-rep`

Effect: Export an SQLite file named report1.sqlite from report1.nsys-rep (assuming it does not already exist). Generate three reports. The first, the `cuda_gpu_trace` report, will be output to the file report1\_cuda\_gpu\_trace.csv in CSV format. The other two reports, `cuda_gpu_kern_sum` and `cuda_api_sum`, will be output to the console as columns of data. Although three reports were given, only two formats and outputs are given. To reconcile this, both the list of formats and outputs is expanded to match the list of reports by repeating the last element.

**Submit report data to a command**

`nsys stats --report cuda_api_sum --format table \ --output @“grep -E (-|Name|cudaFree” test.sqlite`

Effect: Open test.sqlite and run the `cuda_api_sum` script on that file. Generate table data and feed that into the command `grep -E (-|Name|cudaFree)`. The grep command will filter out everything but the header, formatting, and the `cudaFree` data, and display the results to the console.

Note: When the output name starts with @, it is defined as a command. The command is run, and the output of the report is piped to the command’s stdin (standard-input). The command’s stdout and stderr remain attached to the console, so any output will be displayed directly to the console.

Be aware there are some limitations in how the command string is parsed. No shell expansions (including \*, ?, [], and ~) are supported. The command cannot be piped to another command, nor redirected to a file using shell syntax. The command and command arguments are split on whitespace, and no quotes (within the command syntax) are supported. For commands that require complex command line syntax, it is suggested that the command be put into a shell script file, and the script designated as the output command

<a id="example-output-from-stats-option"></a>
## Example Output from `--stats` Option

The `nsys stats` command can be used post analysis to generate specific or personalized reports. For a default fixed set of summary statistics to be automatically generated, you can use the `--stats` option with the `nsys profile` or `nsys start` command to generate a fixed set of useful summary statistics.

If your run traces CUDA, these include CUDA API, Kernel, and Memory Operation statistics:

![CUDA Statistics](https://archive.docs.nvidia.com/nsight-systems/2024.3/_images/3407-profile-cuda-summary.png)

If your run traces OS runtime events or NVTX push-pop ranges:

![OS runtime and NVTX Statistics](https://archive.docs.nvidia.com/nsight-systems/2024.3/_images/3407-profile-osrt-nvtx-summary.png)

If your run traces graphics debug markers these include DX11 debug markers, DX12 debug markers, Vulkan debug markers or KHR debug markers:

![Graphics Vulkan debug markers Statistics](https://archive.docs.nvidia.com/nsight-systems/2024.3/_images/ue4_infiltrator_vulkan_markers-summary.png)

Recipes for these statistics as well as documentation on how to create your own metrics will be available in a future version of the tool.

<a id="opening-command-line-results-files-for-visualization"></a>
## Opening Command Line Results Files for Visualization

**Open CLI results in GUI**

The CLI will generate an .nsys-rep file after analysis is complete. This file can
be opened in any GUI that is the same version or a more recent version.

The opening of really large, multi-gigabyte, .nsys-rep files may take up all of
the memory on the host computer and lock up the system. This will be fixed in a
later version.

**Importing Windows ETL files**

For Windows targets, ETL files captured with Xperf or the `log.cmd` command
supplied with GPUView in the Windows Performance Toolkit can be imported to
create reports as if they were captured with Nsight Systems’s “WDDM trace” and
“Custom ETW trace” features. Simply choose the .etl file from the Import dialog
to convert it to a .nsys-rep file.

<a id="handling-application-launchers-mpirun-deepspeed-etc"></a>
## Handling Application Launchers (mpirun, deepspeed, etc)

Nsight Systems has built-in API trace support for various communication APIs,
such as MPI, OpenSHMEM, UCX, NCCL and NVSHMEM.
To execute respective programs on multiple different machines (compute nodes),
usually launchers are used, e.g. `mpirun`/`mpiexec` (MPI),
`shmemrun`/`oshrun` (OpenSHMEM),``srun`` (SLURM) or `deepspeed`.

In **single-node profiling** sessions, the Nsight Systems CLI can be prefixed before
the program (binary) or the launcher. In the latter case, the execution of the
launcher will also be profiled and all processes will be recorded into the same
report file, e.g for mpirun

> `nsys profile [nsys args] mpirun [mpirun args] ...`

In **multi-node profiling** sessions, the Nsight Systems CLI has to be prefixed
before the application, but not before the launcher command, e.g. for mpirun

> `mpirun [mpirun args] nsys profile [nsys args] ...`

You can use `%q{OMPI_COMM_WORLD_RANK}` (Open MPI), `%q{PMI_RANK}` (MPICH)
`%q{SLURM_PROCID}` (Slurm) or `%p` in the `-o|--output` option to include
the rank or process ID into the report file name.

**Warning:**
An error will occur, if several processes want to write to the same report file
at the same time.

<a id="profile-a-single-process-or-a-subset-of-processes"></a>
### Profile a Single Process or a Subset of Processes

It might be reasonable to profile only a single or a few representative
processes of a program run, e.g. to reduce the amount of measurement data.

To achieve this, a wrapper script can be used. The following script called
*nsys\_profile.sh* uses nsys to profile MPI rank 0 only.

```
#!/bin/bash

<a id="deepspeed"></a>
# Use $PMI_RANK for MPICH and $SLURM_PROCID with srun.
if [ $OMPI_COMM_WORLD_RANK -eq 0 ]; then
  nsys profile -e NSYS_MPI_STORE_TEAMS_PER_RANK=1 -t mpi "$@"
else
  "$@"
fi
```

You can change the profiling options accordingly and execute with
mpirun [mpirun options] ./nsys\_profile.sh ./myapp [app options].
The above code can be easily adapted for OpenSHMEM and SLURM launchers.

Note

If only a subset of MPI ranks is profiled, set the environment variable
`NSYS_MPI_STORE_TEAMS_PER_RANK=1` to store all members of custom MPI
communicators per MPI rank. Otherwise, the execution might hang or fail with
an MPI error.

<a id="gpu-and-nic-metrics-collection"></a>
### DeepSpeed

DeepSpeed provides a parallel launcher, which launches a Python script on
multiple nodes and/or GPUs. For multi-node runs, a simple wrapper script
(*nsys\_profile.sh*) is required to profile with Nsight Systems.

> #! /bin/bash
> nsys profile -t cuda,mpi,nvtx,cudnn -o rname.%p python …

This above script has to be used with the –no-python
option:

> deepspeed –no\_python [deepspeed args] ./nsys\_profile.sh

### GPU and NIC metrics collection:

If multiple instances of `nsys profile` are executed concurrently on the same
node and GPU and/or NIC metrics collection is enabled, each process will collect
metrics for all available NICs and tries to collect GPU metrics for the
specified devices. This can be avoided with a simple bash script similar to the
following:

```
#!/bin/bash

# Use $SLURM_LOCALID with srun.
if [ $OMPI_COMM_WORLD_LOCAL_RANK -eq 0 ]; then
  nsys profile --nic-metrics=true --gpu-metrics-device=all "$@"
else
  nsys profile "$@"
fi
```

This above script will collect NIC and GPU metrics only for one rank, the node-local rank 0. Alternatively, if one rank per GPU is used, the GPU metrics devices can be specified based on the node-local rank in a wrapper script as follows:

```
#!/bin/bash

# Use $SLURM_LOCALID with srun.
nsys profile -e CUDA_VISIBLE_DEVICES=${OMPI_COMM_WORLD_LOCAL_RANK} \
  --gpu-metrics-device=${OMPI_COMM_WORLD_LOCAL_RANK} "$@"
```
