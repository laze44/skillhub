<a id="cpu-profiling-on-linux"></a>
# CPU Profiling on Linux

Nsight Systems on Linux targets, utilizes the Linux OS’ perf subsystem to sample
CPU Instruction Pointers (IPs) and backtraces, trace CPU context switches, and
sample CPU and OS event counts. The Linux perf tool utilizes the same perf
subsystem.

Nsight Systems Embedded Platforms Edition on Linux kernel prior to v5.15 uses a custom kernel module to
collect the same data. The Nsight Systems CLI command
`nsys status --environment` indicates when the kernel module is used instead
of the Linux OS’ perf subsystem.

**Features**

* **CPU Instruction Pointer / Backtrace Sampling**

  Nsight Systems can sample CPU Instruction Pointers / backtraces periodically.
  The collection of a sample is triggered by a hardware event overflow - e.g. a
  sample is collected after every 1 million CPU reference cycles on a per thread
  basis. In the GUI, samples are shown on the individual thread timelines, in
  the Event Viewer, and in the Top Down, Bottom Up, or Flat views which provide
  histogram-like summaries of the data. IP / backtrace collections can be
  configured in process-tree or system-wide mode. In process-tree mode,
  Nsight Systems will sample the process, and any of its descendants, launched
  by the tool. In system-wide mode, Nsight Systems will sample all processes
  running on the system, including any processes launched by the tool.
* **CPU Context Switch Tracing**

  Nsight Systems can trace every time the OS schedules a thread on a logical
  CPU and every time the OS thread gets unscheduled from a logical CPU. The
  data is used to show CPU utilization and OS thread utilization within the
  Nsight Systems GUI. Context switch collections can be configured in
  process-tree or system-wide mode. In process-tree mode, Nsight Systems will
  trace the process, and any of its descendants, launched by Nsight Systems.
  In system-wide mode, Nsight Systems will trace all processes running on the
  system, including any processes launched by the Nsight Systems.
* **CPU Event Sampling**

  Nsight Systems can periodically sample CPU hardware event counts and OS event
  counts and show the event’s rate over time in the Nsight Systems GUI. Event
  sample collections can be configured in system-wide mode only. In system-wide
  mode, Nsight Systems will sample event counts of all CPUs and the OS event
  counts running on the system. Event counts are not directly associated with
  processes or threads.
* **CPU Core Metrics**

  Nsight Systems can access and make available information about CPU core metrics.
  This functionality is available only on Linux and only for the NVIDIA Grace
  CPU. The `--cpu-core-metrics=help` command will list 39 different metrics,
  Those metrics are described in the [Grace Performance Tuning
  Guide](https://docs.nvidia.com/grace-performance-tuning-guide.pdf). Then
  selected option IDs can be fed into the `--cpu-core-metrics` switch.

**System Requirements**

* **Paranoid Level**

  The [system’s paranoid level](https://www.kernel.org/doc/Documentation/sysctl/kernel.txt) must be 2 or lower.

| Paranoid Level | CPU IP/backtrace Sampling process-tree mode | CPU IP/backtrace Sampling system-wide mode | CPU Context Switch Tracing process-tree mode | CPU Context Switch Tracing system-wide mode | Event Sampling system-wide mode |
| --- | --- | --- | --- | --- | --- |
| 3 or greater | not available | not available | not available | not available | not available |
| 2 | User mode IP/backtrace samples only | not available | available | not available | not available |
| 1 | Kernel and user mode IP/backtrace samples | not available | available | not available | not available |
| 0, -1 | Kernel and user mode IP/backtrace samples | Kernel and user mode IP/backtrace samples | available | available | hardware and OS events |

* **Kernel Version**

  To support the CPU profiling features utilized by Nsight Systems, the kernel
  version must be greater than or equal to v4.3. RedHat has backported the
  required features to the v3.10.0-693 kernel. RedHat distros and their
  derivatives (e.g. CentOS) require a 3.10.0-693 or later kernel. Use the
  `uname -r` command to check the kernel’s version.
* **perf\_event\_open syscall**

  The perf\_event\_open syscall needs to be available. When running within a
  Docker container, the default seccomp settings will normally block the
  perf\_event\_open syscall. To workaround this issue, use the Docker
  `run --privileged` switch when launching the docker or modify the docker’s
  seccomp settings. Some VMs (virtual machines), e.g. AWS, may also block the
  perf\_event\_open syscall.
* **Sampling Trigger**

  In some rare case, a sampling trigger is not available. The sampling trigger
  is either a hardware or software event that causes a sample to be collected.
  Some VMs block hardware events from being accessed and therefore, prevent
  hardware events from being used as sampling triggers. In those cases,
  Nsight Systems will fall back to using a software trigger if possible.
* **Checking Your Target System**

  Use the `nsys status --environment` command to check if a system meets the
  Nsight Systems CPU profiling requirements. Example output from this command
  is shown below. Note that this command does not check for Linux capability
  overrides - i.e. if the user or executable files have CAP\_SYS\_ADMIN or
  CAP\_PERFMON capability. Also, note that this command does not indicate if
  system-wide mode can be used.

  ![environment status output](https://archive.docs.nvidia.com/nsight-systems/2024.3/_images/sampling-environment-check2022.png)

**Configuring a CPU Profiling Collection**

When configuring Nsight Systems for CPU Profiling from the CLI, use some or all
of the following options: `--sample`, `--cpuctxsw`, `--event-sample`,
`--backtrace`, `--cpu-core-events`, `--event-sampling-frequency`,
`--os-events`, `--samples-per-backtrace`, and `--sampling-period`.

Details about these options, including examples can be found at
[Profiling from the CLI](01-profiling-from-the-cli.md#cli-profiling).

When configuring from the GUI, the following options are available:

![GUI configuration for CPU profiling](https://archive.docs.nvidia.com/nsight-systems/2024.3/_images/linuxperf-gui-config.png)

The configuration used during CPU profiling is documented in the Analysis Summary:

![CPU profiling in analysis summary](https://archive.docs.nvidia.com/nsight-systems/2024.3/_images/lp-options.png)

As well as in the Diagnosics Summary:

![CPU profiling in diagnostics summary](https://archive.docs.nvidia.com/nsight-systems/2024.3/_images/lp-diagnostics-page.png)

**Visualizing CPU Profiling Results**

Here are example screenshots visualizing CPU profiling results. For details
about navigating the Timeline View and the backtraces, see the section on
Timeline View in the Reading Your Report in the GUI section of the User Guide.

Example of CPU IP/Backtrace Data

![Timeline showing CPU IP/backtrace information](https://archive.docs.nvidia.com/nsight-systems/2024.3/_images/cpu-ipbacktrace.png)

In the timeline, yellow-orange marks can be found under each thread’s timeline
that indicate the moment an IP / backtrace sample was collected on that thread
(e.g. see the yellow-orange marks in the Specific Samples box above). Hovering
the cursor over a mark will cause a tooltip to display the backtrace for that
sample.

Below the Timeline is a drop-down list with multiple options including Events
View, Top-Down View, Bottom-Up View, and Flat View. All four of these views can
be used to view CPU IP / back trace sampling data.

Example of Event Sampling

![CPU Event Sampling in GUI](https://archive.docs.nvidia.com/nsight-systems/2024.3/_images/cpu-eventsampling.png)

Event sampling samples hardware or software event counts during a collection and
then graphs those events as rates on the Timeline. The above screenshot shows
four hardware events. Core and cache events are graphed under the associated CPU
row (see the red box in the screenshot) while uncore and OS events are graphed
in their own row (see the green box in the screenshot). Hovering the cursor over
an event sampling row in the timeline shows the event’s rate at that moment.

**Common Issues**

* **Reducing Overhead Caused By Sampling**

  There are several ways to reduce overhead caused by sampling.

  + disable sampling (i.e. use the `--sampling=none` switch)
  + increase the sampling period (i.e. reduce the sampling rate) using the
    `--sampling-period` switch
  + stop collecting backtraces (i.e. use the `--backtrace=none` switch) or
    collect more efficient backtraces - if available, use the
    `--backtrace=lbr` switch.
  + reduce the number of backtraces collected per sample. See documentation
    for the `--samples-per-backtrace` switch.
* **Throttling**

  The Linux operating system enforces a maximum time to handle sampling
  interrupts. This means that if collecting samples takes more than a specified
  amount of time, the OS will throttle (i.e slow down) the sampling rate to
  prevent the perf subsystem from causing too much overhead. When this occurs,
  sampling data may become irregular even though the thread is very busy.

  ![Throttling see in GUI](https://archive.docs.nvidia.com/nsight-systems/2024.3/_images/throttling.png)

  The above screenshot shows a case where CPU IP / backtrace sampling was
  throttled during a collection. Note the irregular intervals of sampling
  tickmarks on the thread timeline. The number of times a collection throttled
  is provided in the Nsight Systems GUI’s Diagnostics messages. If a collection
  throttles frequently (e.g. 1000s of times), increasing the sampling period
  should help reduce throttling.

  Note

  When throttling occurs, the OS sets a new (lower) maximum sampling rate in
  the procfs. This value must be reset before the sampling rate can be
  increased again. Use the following command to reset the OS’ max sampling
  rate `echo '100000' | sudo tee /proc/sys/kernel/perf_event_max_sample_rate`
* **Sample intervals are irregular**

  My samples are not periodic - why? My samples are clumped up - why? There are
  gaps in between the samples - why? Likely reasons:

  + Throttling, as described above
  + The paranoid level is set to 2. If the paranoid level is set to 2, anytime
    the workload makes a system call and spends time executing kernel mode
    code, samples will not be collected and there will be gaps in the sampling
    data.
  + The sampling trigger itself is not periodic. If the trigger event is not
    periodic, for example, the Instructions Retired. event, sample collection
    will primarily occur when cache misses are occurring.
* **No CPU profiling data is collected**

  There are a few common issues that cause CPU profiling data to not be collected

  + System requirements are not met. Check your system settings with the
    `nsys status --environment` command and see the System Requirements
    section above.
  + I profiled my workload in a Docker container but no sampling data was
    collected. By default, Docker containers prevent the perf\_event\_open
    syscall from being utilized. To override this behavior, launch the Docker
    with the `--privileged` switch or modify the Docker’s
    [seccomp](https://docs.nvidia.com/nsight-systems/index.html#nsight_systems/2018.3.0-x86/07-docker-profiling.htm)settings.
  + I profiled my workload in a Docker container running Ubuntu 20+ running on
    top of a host system running CentOS with a kernel version < 3.10.0-693.
    The `nsys status --environment` command indicated that CPU profiling was
    supported. The host OS kernel version determines if CPU profiling is
    allowed and a CentOS host with a version < 3.10.0-693 is too old. In this
    case, the `nsys status --environment` command is incorrect.
