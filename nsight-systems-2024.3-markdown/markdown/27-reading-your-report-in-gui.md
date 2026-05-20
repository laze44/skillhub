<a id="reading-your-report-in-gui"></a>
# Reading Your Report in GUI

<a id="generating-a-new-report"></a>
## Generating a New Report

Users can generate a new report by stopping a profiling session. If a profiling session has been canceled, a report will not be generated, and all collected data will be discarded.

A new `.nsys-rep` file will be created and put into the same directory as the project file (`.qdproj`).

<a id="opening-an-existing-report"></a>
## Opening an Existing Report

An existing `.nsys-rep` file can be opened using **File > Open…**.

<a id="sharing-a-report-file"></a>
## Sharing a Report File

Report files (`.nsys-rep`) are self-contained and can be shared with other users of Nsight Systems. The only requirement is that the same or newer version of Nsight Systems is always used to open report files.

Project files (`.qdproj`) are currently not shareable, since they contain full paths to the report files.

To quickly navigate to the directory containing the report file, right click on it in the Project Explorer, and choose **Show in folder…** in the context menu.

<a id="report-tab"></a>
## Report Tab

While generating a new report or loading an existing one, a new tab will be created. The most important parts of the report tab are:

* **View selector** — Allows switching between *Multi-report view* (absent for single reports), *Analysis Summary*, *Timeline View*, *Diagnostics Summary*, and *Symbol Resolution Logs* views.

  > ![Page selector](https://archive.docs.nvidia.com/nsight-systems/2024.3/_images/report-view-selector.png)
* **Timeline** — This is where all charts are displayed.
* **Function table** — Located below the timeline, it displays statistical information about functions in the target application in multiple ways.

Additionally, the following controls are available:

* **Zoom slider** — Allows you to vertically zoom the charts on the timeline.

<a id="analysis-summary-view"></a>
## Analysis Summary View

This view shows a summary of the profiling session. In particular, it is useful to review the project configuration used to generate this report. Information from this view can be selected and copied using the mouse cursor.

<a id="diagnostics-summary-view"></a>
## Diagnostics Summary View

This view shows important messages. Some of them were generated during the profiling session, while some were added while processing and analyzing data in the report. Messages can be one of the following types:

* Informational messages
* Warnings
* Errors

To draw attention to important diagnostics messages, a summary line is displayed on the timeline view in the top right corner:

> ![Diagnostics messages](https://archive.docs.nvidia.com/nsight-systems/2024.3/_images/report-diagnostics-link.png)

Information from this view can be selected and copied using the mouse cursor.

<a id="symbol-resolution-logs-view"></a>
## Symbol Resolution Logs View

This view shows all messages related to the process of resolving symbols. It might be useful to debug issues when some of the symbol names in the symbols table of the timeline view are unresolved.

<a id="timeline-view"></a>
## Timeline View

The timeline view consists of two main controls: the timeline at the top, and a bottom pane that contains the events view and the function table. In some cases, when sampling of a process has not been enabled, the function table might be empty and hidden.

The bottom view selector sets the view that is displayed in the bottom pane.

> ![Bottom view selection](https://archive.docs.nvidia.com/nsight-systems/2024.3/_images/bottom-view-selector.png)

<a id="timeline"></a>
### Timeline

Timeline is a versatile control that contains a tree-like **hierarchy** on the left, a *line labels* column in the center, and the corresponding *charts* on the right. The line labels column can be hidden by using the timeline options.

![Timeline Options button](https://archive.docs.nvidia.com/nsight-systems/2024.3/_images/line-labels-column.png)

Contents of the hierarchy depend on the project settings used to collect the report. For example, if a certain feature has not been enabled, corresponding rows will not be show on the timeline.

To generate a timeline screenshot without opening the full GUI, use the command

```
nsys-ui.exe --screenshot filename.nsys-rep
```

<a id="timeline-options"></a>
### Timeline Options

While it’s possible to change some timeline options globally using the **Tools > Options** menu, it’s also possible to change some options for a particular open report. There is “Options…” button near the View Selector:

> ![Timeline Options button](https://archive.docs.nvidia.com/nsight-systems/2024.3/_images/timeline-options-button.png)

This button will show a dialog that allows showing/hiding the following:

* correlation arrows;
* line labels;
* CPU occupancy chart.

By default, the timeline will be based on session time. If you would like to
switch to global time, click on the small arrow at the top of the leftmost
column to reveal the dropdown shown below:

> ![system time dropdown](https://archive.docs.nvidia.com/nsight-systems/2024.3/_images/system-time.png)

<a id="events-view"></a>
### Events View

The Events View provides a tabular display of the trace events. The view contents can be searched and sorted.

Double-clicking an item in the Events View automatically focuses the Timeline View on the corresponding timeline item.

API calls, GPU executions, and debug markers that occurred within the boundaries of a debug marker are displayed nested to that debug marker. Multiple levels of nesting are supported.

Events view recognizes these types of debug markers:

* NVTX
* Vulkan VK\_EXT\_debug\_marker markers, VK\_EXT\_debug\_utils labels
* PIX events and markers
* OpenGL KHR\_debug markers

![Events View nested debug markers](https://archive.docs.nvidia.com/nsight-systems/2024.3/_images/events-view-nested-markers.png)

You can copy and paste from the events view by highlighting rows, using **Shift** or **Ctrl** to enable multi-select. Right clicking on the selection will give you a copy option.

![Events View copy selection](https://archive.docs.nvidia.com/nsight-systems/2024.3/_images/event-copy.png)

Pasting into text gives you a tab separated view:

![Events View paste into notepad](https://archive.docs.nvidia.com/nsight-systems/2024.3/_images/event-paste-notepad.png)

Pasting into spreadsheet properly copies into rows and columns:

![Events View paste into spreadsheet](https://archive.docs.nvidia.com/nsight-systems/2024.3/_images/event-paste-spreadsheet.png)

<a id="function-table-modes"></a>
### Function Table Modes

> ![Function table modes](https://archive.docs.nvidia.com/nsight-systems/2024.3/_images/function-table-modes.png)

The function table can work in three modes:

* **Top-Down View** — In this mode, expanding top-level functions provides information about the *callee* functions. One of the top-level functions is typically the main function of your application, or another entry point defined by the runtime libraries.
* **Bottom-Up View** — This is a reverse of the Top-Down view. On the top level, there are functions directly hit by the sampling profiler. To explore all possible call chains leading to these functions, you need to expand the subtrees of the top-level functions.
* **Flat View** — This view enumerates all functions ever observed by the profiler, even if they have never been directly hit, but just appeared somewhere on the call stack. This view typically provides a high-level overview of which parts of the code are CPU-intensive.

Each of the views helps understand particular performance issues of the application being profiled. For example:

* When trying to find specific bottleneck functions that can be optimized, the Bottom-Up view should be used. Typically, the top few functions should be examined. Expand them to understand in which contexts they are being used.
* To navigate the call tree of the application and while generally searching for algorithms and parts of the code that consume unexpectedly large amount of CPU time, the Top-Down view should be used.
* To quickly assess which parts of the application, or high level parts of an algorithm, consume significant amount of CPU time, use the Flat view.

The Top-Down and Bottom-Up views have *Self* and *Total* columns, while the Flat view has a *Flat* column. It is important to understand the meaning of each of the columns:

* Top-Down view

  + **Self** column denotes the relative amount of time spent executing instructions of this particular function.
  + **Total** column shows how much time has been spent executing this function, including all other functions called from this one. Total values of sibling rows sum up to the Total value of the parent row, or 100% for the top-level rows.
* Bottom-Up view

  + **Self** column for *top-level rows*, as in the Top-Down view, shows how much time has been spent directly in this function. Self times of all top-level rows add up to 100%.
  + **Self** column for *children rows* breaks down the value of the parent row based on the various call chains leading to that function. Self times of sibling rows add up to the value of the parent row.
* Flat view

  + **Flat** column shows how much time this function has been anywhere on the call stack. Values in this column do not add up or have other significant relationships.

Note

If low-impact functions have been filtered out, values may not add up correctly to 100%, or to the value of the parent row. This filtering can be disabled.

Contents of the symbols table is tightly related to the timeline. Users can apply and modify filters on the timeline, and they will affect which information is displayed in the symbols table:

* **Per-thread filtering** — Each thread that has sampling information associated with it has a checkbox next to it on the timeline. Only threads with selected checkboxes are represented in the symbols table.
* **Time filtering** — A time filter can be setup on the timeline by pressing the left mouse button, dragging over a region of interest on the timeline, and then choosing **Filter by selection** in the dropdown menu. In this case, only sampling information collected during the selected time range will be used to build the symbols table.

Note

If too little sampling data is being used to build the symbols table (for example, when the sampling rate is configured to be low, and a short period of time is used for time-based filtering), the numbers in the symbols table might not be representative or accurate in some cases.

<a id="function-table-notes"></a>
### Function Table Notes

**Last Branch Records vs Frame Pointers**

Two of the mechanisms available for collecting backtraces are Intel Last Branch Records (LBRs) and frame pointers. LBRs are used to trace every branch instruction via a limited set of hardware registers. They can be configured to generate backtraces but have finite depth based on the CPU’s microarchitecture. LBRs are effectively free to collect but may not be as deep as you need in order to fully understand how the workload arrived a specific Instruction Pointer (IP).

Frame pointers only work when a binary is compiled with the `-fno-omit-frame-pointer` compiler switch. To determine if frame pointers are enabled on an x86\_64 binary running on Linux, dump a binary’s assembly code using the `objdump -d [binary_file]` command and look for this pattern at the beginning of all functions;

```
push   %rbp
mov    %rsp,%rbp
```

When frame pointers are available in a binary, full stack traces will be captured. Note that libraries that are frequently used by apps and ship with the operating system, such as libc, are generated in release mode and therefore do not include frame pointers. Frequently, when a backtrace includes an address from a system library, the backtrace will fail to resolve further as the frame pointer trail goes cold due to a missing frame pointer.

A simple application was developed to show the difference. The application calls function a(), which calls b(), which calls c(), etc. Function z() calls a heavy compute function called matrix\_multiply(). Almost all of the IP samples are collected while matrix\_multiple is executing. The next two screen shots show one of the main differences between frame pointers and LBRs.

> ![frame pointer backtrace](https://archive.docs.nvidia.com/nsight-systems/2024.3/_images/frame-pointers.png)

> ![lbr backtrace](https://archive.docs.nvidia.com/nsight-systems/2024.3/_images/lbr-backtrace.png)

Note that the frame pointer example, shows the full stack trace while the LBR example, only shows part of the stack due to the limited number of LBR registers in the CPU.

**Kernel Samples**

When an IP sample is captured while a kernel mode (i.e. operating system) function is executing, the sample will be shown with an address that starts with 0xffffffff and map to the [kernel.kallsyms] module.

> ![kernel mode sample backtrace](https://archive.docs.nvidia.com/nsight-systems/2024.3/_images/kernel-mode-sample.png)

**[vdso]**

Samples may be collected while a CPU is executing functions in the Virtual Dynamic Shared Object. In this case, the sample will be resolved (i.e. mapped) to the [vdso] module. The vdso [man page](http://man7.org/linux/man-pages/man7/vdso.7.html) provides the following description of the vdso:

```
The “vDSO“ (virtual dynamic shared object) is a small shared library
that the kernel automatically maps into the address space of all
user-space applications.  Applications usually do not need to concern
themselves with these details as the vDSO is most commonly called by
the C library.  This way you can code in the normal way using
standard functions and the C library will take care of using any
functionality that is available via the vDSO.

Why does the vDSO exist at all?  There are some system calls the
kernel provides that user-space code ends up using frequently, to the
point that such calls can dominate overall performance. This is due
both to the frequency of the call as well as the context-switch
overhead that results from exiting user space and entering the
kernel.
```

**[Unknown]**

When an address can not be resolved (i.e. mapped to a module), its address within the process’ address space will be shown and its module will be marked as [Unknown].

<a id="filter-dialog"></a>
### Filter Dialog

> ![Filter dialog](https://archive.docs.nvidia.com/nsight-systems/2024.3/_images/report-filter-dialog.png)

* **Collapse unresolved lines** is useful if some of the binary code does not have symbols. In this case, subtrees that consist of only unresolved symbols get collapsed in the Top-Down view, since they provide very little useful information.
* **Hide functions with CPU usage below X%** is useful for large applications, where the sampling profiler hits lots of function just a few times. To filter out the “long tail,” which is typically not important for CPU performance bottleneck analysis, this checkbox should be selected.

<a id="example-of-using-timeline-with-function-table"></a>
### Example of Using Timeline with Function Table

Here is an example walkthrough of using the timeline and function table with Instruction Pointer (IP)/backtrace Sampling Data

**Timeline**

When a collection result is opened in the Nsight Systems GUI, there are multiple ways to view the CPU profiling data - especially the CPU IP / backtrace data.

![Timeline showing CPU IP/backtrace information](https://archive.docs.nvidia.com/nsight-systems/2024.3/_images/cpu-ipbacktrace.png)

In the timeline, yellow-orange marks can be found under each thread’s timeline that indicate the moment an IP / backtrace sample was collected on that thread (e.g. see the yellow-orange marks in the Specific Samples box above). Hovering the cursor over a mark will cause a tooltip to display the backtrace for that sample.

Below the Timeline is a drop-down list with multiple options including Events View, Top-Down View, Bottom-Up View, and Flat View. All four of these views can be used to view CPU IP / backtrace sampling data.

If the Bottom-Up View is selected, here is the sampling summary shown in the bottom half of the Timeline View screen. Notice that the summary includes the phrase “65,022 samples are used” indicating how many samples are summarized. By default, functions that were found in less less than 0.5% of the samples are not show. Use the `filter` button to modify that setting.

![Timeline showing CPU IP/backtrace information](https://archive.docs.nvidia.com/nsight-systems/2024.3/_images/ip-backtrace-sampling-filter.png)

When sampling data is filtered, the Sampling Summary will summarize the selected samples. Samples can be filtered on an OS thread basis, on a time basis, or both. Above, deselecting a checkbox next to a thread removes its samples from the sampling summary. Dragging the cursor over the timeline and selecting “Filter and Zoom In” chooses the samples during the time selected, as seen below. The sample summary includes the phrase “0.35% (225 samples) of data is shown due to applied filters” indicating that only 225 samples are included in the summary results.

![Timeline showing CPU IP/backtrace information, filtered](https://archive.docs.nvidia.com/nsight-systems/2024.3/_images/ip-backtrace-filtered.png)

Deselecting threads one at a time by deselecting their checkbox can be tedious. Click on the down arrow next to a thread and choose Show Only This Thread to deselect all threads except that thread.

![How to deselect all threads except one](https://archive.docs.nvidia.com/nsight-systems/2024.3/_images/deselect-thread.png)

If Events View is selected in the Timeline View’s drop-down list, right click on a specific thread and choose Show in Events View. The samples collected while that thread executed will be shown in the Events View. Double clicking on a specific sample in the Events view causes the timeline to show when that sample was collected - see the green boxes below. The backtrace for that sample is also shown in the Events View.

![events view](https://archive.docs.nvidia.com/nsight-systems/2024.3/_images/events-view-click.png)

**Backtraces**

To understand the code path used to get to a specific function shown in the sampling summary, right click on a function and select Expand.

![expand backtrace](https://archive.docs.nvidia.com/nsight-systems/2024.3/_images/expand-backtrace.png)

The above shows what happens when a function’s backtraces are expanded. In this case, the PCQueuePop function was called from the CmiGetNonLocal function which was called by the CsdNextMessage function which was called by the CsdScheduleForever function. The [Max depth] string marks the end of the collected backtrace.

![zoom in expand backtrace](https://archive.docs.nvidia.com/nsight-systems/2024.3/_images/zoomed-expand-backtrace.png)

Note that, by default, backtraces with less than 0.5% of the total backtraces are hidden. This behavior can make the percentage results hard to understand. If all backtraces are shown (i.e. the filter is disabled), the results look very different and the numbers add up as expected. To disable the filter, click on the Filter… button and uncheck the Hide functions with CPU usage below X% checkbox.

![no function filter backtraces](https://archive.docs.nvidia.com/nsight-systems/2024.3/_images/no-filter-backtraces.png)

When the filter is disabled, the backtraces are recalculated. Note that you may need to right click on the function and select Expand again to get all of the backtraces to be shown.

![reset backtraces](https://archive.docs.nvidia.com/nsight-systems/2024.3/_images/reset-backtraces.png)

When backtraces are collected, the whole sample (IP and backtrace) is handled as a single sample. If two samples have the exact same IP and backtrace, they are summed in the final results. If two samples have the same IP but a different backtrace, they will be shown as having the same leaf (i.e. IP) but a different backtrace. As mentioned earlier, when backtraces end, they are marked with the [Max depth] string (unless the backtrace can be traced back to its origin - e.g. \_\_libc\_start\_main) or the backtrace breaks because an IP cannot be resolved.

Above, the leaf function is PCQueuePop. In this case, there are 11 different backtraces that lead to PCQueuPop - all of them end with [Max depth]. For example, the dominant path is PCQueuPop<-CmiGetNonLocal<-CsdNextmessage<-CsdScheduleForever<-[Max depth]. This path accounts for 5.67% of all samples as shown in line 5 (red numbers). The second most dominant path is PCQueuPop<-CmiGetNonLocal<-[Max depth] which accounts for 0.44% of all samples as shown in line 24 (red numbers). The path PCQueuPop<-CmiGetNonLocal<-CsdNextmessage<-CsdScheduleForever<-Sequencer::integrate(int)<-[Max depth] accounts for 0.03% of the samples as shown in line 7 (red numbers). Adding up percentages shown in the [Max depth] lines (lines 5, 7, 9, 13, 15, 16, 17, 19, 21, 23, and 24) generates 7.04% which equals the percentage of samples associated with the PCQueuePop function shown in line 0 (red numbers).

<a id="multi-report-timeline-views"></a>
## Multi-Report Timeline Views

<a id="viewing-multiple-reports-in-separate-panes"></a>
### Viewing Multiple Reports in Separate Panes

You have the option of looking at two or more Nsight Systems results files in
separate panes. To do so, open each in a tab. Grab one of the tabs and undoc:

> ![One tab in gui is floating above the screen](https://archive.docs.nvidia.com/nsight-systems/2024.3/_images/pane-undocked.png)

When you hover with that in the middle of the GUI, you will see options for
where to dock the pane:

> ![Arrows in the GUI show where you can dock the tab](https://archive.docs.nvidia.com/nsight-systems/2024.3/_images/pane-to-dock.png)

Multiple reports can be docked in the window.

> ![Picture of GUI with four reports docked.](https://archive.docs.nvidia.com/nsight-systems/2024.3/_images/pane-multi-dock.png)

<a id="viewing-multiple-reports-in-the-same-timeline"></a>
### Viewing Multiple Reports in the Same Timeline

You can open several reports in a single timeline. This could be done using one
of these methods:

* **File > Open…** in the main menu, and select several report files.
* **File > New multi-report view** in the main menu, add report files that you
  want to open in the Multi-report view, and click the “Apply” button.

  ![New multi-report view](https://archive.docs.nvidia.com/nsight-systems/2024.3/_images/new-multi-report-view.png)

Multi-report view contains simple editor that allows to add/remove some report
files and will load them all on a single timeline after applying that set of
reports.

> ![Multi-report-view](https://archive.docs.nvidia.com/nsight-systems/2024.3/_images/multi-report-view.png)

When reports are loaded, one can use the View Selector to open the Multi-report
view again, change the set of reports, and click on “Apply” button to reload the
timeline with the new set of reports.

The selected set of reports can be saved as a Multi-report view document and
could be opened later to load the same set again.

<a id="time-synchronization"></a>
### Time Synchronization

When multiple reports are loaded into a single timeline, timestamps between them
need to be adjusted, such that events that happened at the same time appear to
be aligned.

Nsight Systems can automatically adjust timestamps based on **UTC time**
recorded around the collection start time. This method is used by default when
other more precise methods are not available. This time can be seen as `UTC
time at t=0` in the *Analysis Summary* page of the report file. Refer to your
OS documentation to learn how to sync the software clock using the Network Time
Protocol (NTP). NTP-based time synchronization is not very precise, with the
typical errors on the scale of one to tens of milliseconds.

Reports collected on the same physical machine can use synchronization based on
**Timestamp Counter (TSC) values**. These are platform-specific counters,
typically accessed in user space applications using the RDTSC instruction on
x86\_64 architecture, or by reading the CNTVCT register on Arm64. Their values
converted to nanoseconds can be seen as `TSC value at t=0` in the *Analysis
Summary* page of the report file. Reports synchronized using TSC values can be
aligned with nanoseconds-level precision.

TSC-based time synchronization is activated automatically, when Nsight Systems
detects that reports come from same target and that the same TSC value
corresponds to very close UTC times. Targets are considered to be the same when
either explicitly set environment variables `NSYS_HW_ID` are the same for both
reports or when target hostnames are the same and `NSYS_HW_ID` is not set for
either target. The difference between UTC and TSC time offsets must be below 1
second to choose TSC-based time synchronization.

To find out which synchronization method was used, navigate to the *Analysis
Summary* tab of an added report and check the `Report alignment source`
property of a target. Note, that the first report won’t have this parameter.

![TODO](https://archive.docs.nvidia.com/nsight-systems/2024.3/_images/report-alignment-source-TSC.png)
![TODO](https://archive.docs.nvidia.com/nsight-systems/2024.3/_images/report-alignment-source-UTC.png)

When loading multiple reports into a single timeline, it is always advisable to
first check that time synchronization looks correct, by zooming into
synchronization or communication events that are expected to be aligned.

<a id="timeline-hierarchy"></a>
### Timeline Hierarchy

When reports are added to the same timeline Nsight Systems will automatically
line them up by timestamps as described above. If you want Nsight Systems to
also recognize matching process or hardware information, you will need to set
environment variables `NSYS_SYSTEM_ID` and `NSYS_HW_ID` as shown below at
the time of report collection (such as when using “nsys profile …” command).

When loading a pair of given report files into the same timeline, they will be
merged in one of the following configurations:

* Different hardware — is used when reports are coming from different physical
  machines, and no hardware resources are shared in these reports. This mode
  is used when neither `NSYS_HW_ID` or `NSYS_SYSTEM_ID` is set and target
  hostnames are different or absent, and can be additionally signalled by
  specifying different `NSYS_HW_ID` values.
* Different systems, same hardware — is used when reports are collected on
  different virtual machines (VMs) or containers on the same physical machine.
  To activate this mode, specify the same value of `NSYS_HW_ID` when
  collecting the reports.
* Same system — is used when reports are collected within the same operating
  system (or container) environment. In this mode a process identifier (PID)
  100 will refer to the same process in both reports. To manually activate this
  mode, specify the same value of `NSYS_SYSTEM_ID` when collecting the
  reports. This mode is automatically selected when target hostnames are the
  same and neither `NSYS_HW_ID` or `NSYS_SYSTEM_ID` is provided.

The following diagrams demonstrate typical cases:

![TODO](https://archive.docs.nvidia.com/nsight-systems/2024.3/_images/report-tiling-diagram.png)

<a id="example-mpi"></a>
### Example: MPI

A typical scenario is when a computing job is run using one of the MPI
implementations. Each instance of the app can be profiled separately, resulting
in multiple report files. For example:

```

<a id="limitations-on-syncing-multiple-reports-in-timeline"></a>
# Run MPI job without the profiler:
mpirun <mpirun-options> ./myApp

<a id="add-on-graphs-flame-graph"></a>
# Run MPI job and profile each instance of the application:
mpirun <mpirun-options> nsys profile -o report-%p <nsys-options>./myApp
```

When each MPI rank runs on a different node, the command above works fine, since
the default pairing mode (different hardware) will be used.

When all MPI ranks run the localhost only, use this command (value “A” was
chosen arbitrarily, it can be any non-empty string):

`NSYS_SYSTEM_ID=A mpirun <mpirun-options> nsys profile -o report-%p < nsys -options> ./myApp`

For convenience, the MPI rank can be encoded into the report filename. For
Open MPI, use the following command to create report files based on the global
rank value:

`mpirun <mpirun-options> nsys profile -o report-%q{OMPI_COMM_WORLD_RANK} < nsys -options> ./myApp`

MPICH-based implementations set the environment variable `PMI_RANK` and Slurm
(`srun`) provides the global MPI rank in `SLURM_PROCID`.

### Limitations on Syncing Multiple Reports in Timeline

* Only report files collected with Nsight Systems version 2021.3 and newer are
  fully supported.
* Sequential reports collected in a single CLI profiling session cannot be
  loaded into a single timeline yet.

## Add-on Graphs - Flame Graph

The generation of Flame Graphs from Nsight Systems reports is not a built-in
feature, but it is possible to create such graphs from Nsight Systems reports
with the script stackcollapse\_nsys.py located at
<nsys-install-dir>/<host-folder>/Scripts/Flamegraph.
There is also a README.md file at that location with
additional usage details.

**Requirements:**

* `flamegraph.pl` from [Brendan Gregg’s FlameGraph
  github](https://github.com/brendangregg/FlameGraph),
* Perl

**Usage**

Generating flamegraph from Nsight Systems report file:

* Linux

`` `
python3 stackcollapse_nsys.py report.nsys-rep | ./flamegraph.pl > result_flamegraph.svg
` ``

* Windows

`` `
PowerShell -Command "python stackcollapse_nsys.py report.nsys-rep | perl flamegraph.pl > result_flamegraph.svg"
` ``

The script exports the report to SQLite, queries the CPU samples and passes them
as input to flamegraph.pl.

**Parameters**

The following parameters can be passed to the script:

| Short | Long | Default | Switch Description |
| --- | --- | --- | --- |
|  | `--nsys` | Current Nsight Systems CLI installation location | Path to the Nsight Systems CLI directory (for ex: /opt/nvidia/nsight-systems/2022.4.1/target-linux-x64). |
| -o | `--out` | Output is written to stdout | Path to a result file containing a data suitable for flamegraph.pl. |
|  | `--full_function_names` | False | Use full function names with return type, arguments and expanded templates, if available. |

Note

By default, the script tries to shorten function definitions (eliminating
return type, arguments and templates). In some complex cases
shortening may fail and return a full function definition. To disable
shortening defining `--full_function_names=False` argument can be used.

Here is an example of a Flame Graph generated from an Nsight Systems report. The
program was a debug build of GROMACS, running on two ranks, each running two
OpenMP threads.

> ![Flamegraph generated from Nsight Systems collection](https://archive.docs.nvidia.com/nsight-systems/2024.3/_images/flamegraph.png)
