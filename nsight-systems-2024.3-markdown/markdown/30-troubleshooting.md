<a id="troubleshooting"></a>
# Troubleshooting

<a id="general-troubleshooting"></a>
## General Troubleshooting

**Profiling**

If the profiler behaves unexpectedly during the profiling session, or the profiling session fails to start, try the following steps:

* Close the host application.
* Restart the target device.
* Start the host application and connect to the target device.

Nsight Systems uses a settings file (`NVIDIA Nsight Systems.ini`) on the host to store information about loaded projects, report files, window layout configuration, etc. Location of the settings file is described in the **Help → About** dialog. Deleting the settings file will restore Nsight Systems to a fresh state, but all projects and reports will disappear from the Project Explorer.

**Environment Variables**

By default, Nsight Systems writes temporary files to `/tmp` directory. If you are using a system that does not allow writing to `/tmp` or where the `/tmp` directory has limited storage you can use the TMPDIR environment variable to set a different location. An example:

```
TMPDIR=/testdata ./bin/nsys profile -t cuda matrixMul
```

Environment variable control support for Windows target trace is not available, but there is a quick workaround:

* Create a batch file that sets the env vars and launches your application.
* Set Nsight Systems to launch the batch file as its target, i.e. set the project settings target path to the path of batch file.
* Start the trace. Nsight Systems will launch the batch file in a new cmd instance and trace any child process it launches. In fact, it will trace the whole process tree whose root is the cmd running your batch file.

**WebGL Testing**

Nsight Systems cannot profile using the default Chrome launch command. To profile WebGL please follow the following command structure:

```
“C:\Program Files (x86)\Google\Chrome\Application\chrome.exe”
       --inprocess-gpu --no-sandbox --disable-gpu-watchdog --use-angle=gl
       https://webglsamples.org/aquarium/aquarium.html
```

**Common Issues with QNX Targets**

* Make sure that `tracelogger` utility is available and can be run on the target.
* Make sure that `/tmp` directory is accessible and supports sub-directories.
* When switching between Nsight Systems versions, processes related to the previous version, including profiled applications forked by the daemon, must be killed before the new version is used. If you experience issues after switching between Nsight Systems versions, try rebooting the target.

<a id="cli-troubleshooting"></a>
## CLI Troubleshooting

**.nsys-rep file will not load**

If you have collected a report file using the CLI and the report will not open
in the GUI, check to see that your GUI version is the same or greater than the
CLI version you used. If it is not, download a new version of the Nsight Systems
GUI and you will be able to load and visualize your report.

This situation occurs most frequently when you update Nsight Systems using a CLI
only package, such as the package available from the NVIDIA HPC SDK.

**.nsys-rep file not generated**

The CLI initially generates a .qdstrm file. The .qdstrm file is an intermediate
result file, not intended for multiple imports. It needs to be processed. Usually
this happens automatically. If it does not, you can use the standalone
QdstrmImporter utility to generate an optimized .nsys-rep file. You can then use
this file to visualize locally, to open the result on a different machine, or
for sharing results with teammates.

The CLI and QdstrmImporter versions must match to convert a .qdstrm file into a
.nsys-rep file. This .nsys-rep file can then be opened in the same version or
more recent versions of the GUI.

To run QdstrmImporter on the host system, find the QdstrmImporter binary in
the Host-x86\_64 directory in your installation. QdstrmImporter is available for
all host platforms. See options below.

To run QdstrmImporter on the target system, copy the Linux Host-x86\_64 directory
to the target Linux system or install Nsight Systems for Linux host directly on
the target. The Windows or macOS host QdstrmImporter will not work on a
Linux Target. See options below.

| Short | Long | Parameter | Description |
| --- | --- | --- | --- |
| -h | `--help` |  | Help message providing information about available options and their parameters. |
| -v | `--version` |  | Output QdstrmImporter version information |
| -i | `--input-file` | filename or path | Import .qdstrm file from this location. |
| -o | `--output-file` | filename or path | Provide a different file name or path for the resulting .nsys-rep file. Default is the same name and path as the .qdstrm file. |

<a id="launch-processes-in-stopped-state"></a>
## Launch Processes in Stopped State

In many cases, it is important to profile an application from the very beginning of its execution. When launching processes, Nsight Systems takes care of it by making sure that the profiling session is fully initialized before making the `exec()` system call on Linux.

If the process launch capabilities of Nsight Systems are not sufficient, the application should be launched manually, and the profiler should be configured to attach to the already launched process. One approach would be to call `sleep()` somewhere early in the application code, which would provide time for the user to attach to the process in Nsight Systems Embedded Platforms Edition, but there are two other more convenient mechanisms that can be used on Linux, without the need to recompile the application. (Note that the rest of this section is only applicable to Linux-based target devices.)

Both mechanisms ensure that between the time the process is created (and therefore its PID is known) and the time any of the application’s code is called, the process is stopped and waits for a signal to be delivered before continuing.

<a id="ld-preload"></a>
### LD\_PRELOAD

The first mechanism uses `LD_PRELOAD` environment variable. It only works with dynamically linked binaries, since static binaries do not invoke the runtime linker, and therefore are not affected by the `LD_PRELOAD` environment variable.

* For ARMv7 binaries, preload

  ```
  /opt/nvidia/nsight_systems/libLauncher32.so
  ```
* Otherwise if running from host, preload

  ```
  /opt/nvidia/nsight_systems/libLauncher64.so
  ```
* Otherwise if running from CLI, preload

  ```
  [installation_directory]/libLauncher64.so
  ```

The most common way to do that is to specify the environment variable as part of the process launch command, for example:

```
$ LD_PRELOAD=/opt/nvidia/nsight_systems/libLauncher64.so ./my-aarch64-binary --arguments
```

When loaded, this library will send itself a `SIGSTOP` signal, which is equivalent to typing `Ctrl+Z` in the terminal. The process is now a background job, and you can use standard commands like jobs, `fg` and `bg` to control them. Use `jobs -l` to see the PID of the launched process.

When attaching to a stopped process, Nsight Systems will send `SIGCONT` signal, which is equivalent to using the `bg` command.

<a id="launcher"></a>
### Launcher

The second mechanism can be used with any binary. Use `[installation_directory]/launcher` to launch your application, for example:

```
$ /opt/nvidia/nsight_systems/launcher ./my-binary --arguments
```

The process will be launched, daemonized, and wait for `SIGUSR1` signal. After attaching to the process with Nsight Systems, the user needs to manually resume execution of the process from command line:

```
$ pkill -USR1 launcher
```

Note

Note that `pkill` will send the signal to any process with the matching name. If that is not desirable, use `kill` to send it to a specific process. The standard output and error streams are redirected to `/tmp/stdout_<PID>.txt` and `/tmp/stderr_<PID>.txt`.

The launcher mechanism is more complex and less automated than the LD\_PRELOAD option, but gives more control to the user.

<a id="gui-troubleshooting"></a>
## GUI Troubleshooting

If opening the Nsight Systems Linux GUI fails with one of the following errors, you may be missing some required libraries:

```
This application failed to start because it could not find or load the Qt platform plugin "xcb" in "". Available platform plugins are: xcb. Reinstalling the application may fix this problem.
```

or

```
error while loading shared libraries: [library_name]: cannot open shared object file: No such file or directory
```

<a id="ubuntu-18-04-20-04-22-04-and-centos-7-8-9-with-root-privileges"></a>
### Ubuntu 18.04/20.04/22.04 and CentOS 7/8/9 with root privileges

* Launch the following command, which will install all the required libraries in system directories:

  ```
  [installation_path]/host-linux-[arch]/Scripts/DependenciesInstaller/install-dependencies.sh
  ```
* Launch the Linux GUI as usual.

<a id="ubuntu-18-04-20-04-22-04-and-centos-7-8-9-without-root-privileges"></a>
### Ubuntu 18.04/20.04/22.04 and CentOS 7/8/9 without root privileges

* Choose the directory where dependencies will be installed (`dependencies_path`). This directory should be writeable for the current user.
* Launch the following command (if it has already been run, move to the next step), which will install all the required libraries in `[dependencies_path]`:

  ```
  [installation_path]/host-linux-[arch]/Scripts/DependenciesInstaller/install-dependencies-without-root.sh [dependencies_path]
  ```
* Further, use the following command to launch the Linux GUI:

  ```
  source [installation_path]/host-linux-[arch]/Scripts/DependenciesInstaller/setup-dependencies-environment.sh [dependencies_path] && [installation_path]/host-linux-x64/nsys-ui
  ```

<a id="other-platforms-or-if-the-previous-steps-did-not-help"></a>
### Other platforms, or if the previous steps did not help

Launch Nsight Systems using the following command line to determine which libraries are missing and install them.

```
$ QT_DEBUG_PLUGINS=1 ./nsys-ui
```

If the workload does not run when launched via Nsight Systems or the timeline is empty, check the stderr.log and stdout.log (click on drop-down menu showing **Timeline View** and click on **Files**) to see the errors encountered by the app.

> ![Stderr Log](https://archive.docs.nvidia.com/nsight-systems/2024.3/_images/stderr-log.png)

<a id="symbol-resolution"></a>
## Symbol Resolution

If stack trace information is missing symbols and you have a symbol file, you can manually re-resolve using the ResolveSymbols utility. This can be done by right-clicking the report file in the Project Explorer window and selecting “Resolve Symbols…”.

Alternatively, you can find the utility as a separate executable in the `[installation_path]\Host` directory. This utility works with ELF format files, with Windows PDB directories and symbol servers, or with files where each line is in the format `<start><length><name>`.

| Short | Long | Argument | Description |
| --- | --- | --- | --- |
| -h | `--help` |  | Help message providing information about available options. |
| -l | `--process-list` |  | Print global process IDs list |
| -s | `--sym-file` | filename | Path to symbol file |
| -b | `--base-addr` | address | If set then <start> in symbol file is treated as relative address starting from this base address |
| -p | `--global-pid` | pid | Which process in the report should be resolved. May be omitted if there is only one process in the report. |
| -f | `--force` |  | This option forces use of a given symbol file. |
| -i | `--report` | filename | Path to the report with unresolved symbols. |
| -o | `--output` | filename | Path and name of the output file. If it is omitted then “resolved” suffix is added to the original filename. |
| -d | `--directories` | directory paths | List of symbol folder paths, separated by semi-colon characters. Available only on Windows. |
| -v | `--servers` | server URLs | List of symbol servers that uses the same format as `_NT_SYMBOL_PATH` environment variable, i.e. `srv*<LocalStore>*<SymbolServerURL>`. Available only on Windows. |
| -n | `--ignore-nt-sym-path` |  | Ignore the symbol locations stored in the `_NT_SYMBOL_PATH` environment variable. Available only on Windows. |

<a id="broken-backtraces-on-tegra"></a>
### Broken Backtraces on Tegra

In Nsight Systems Embedded Platforms Edition, in the symbols table there is a special entry called **Broken backtraces**. This entry is used to denote the point in the call chain where the unwinding algorithms used by Nsight Systems could not determine what is the next (caller) function.

Broken backtraces happen because there is no information related to the current function that the unwinding algorithms can use. In the Top-Down view, these functions are immediate children of the Broken backtraces row.

One can eliminate broken backtraces by modifying the build system to provide at least one kind of unwind information. The types of unwind information, used by the algorithms in Nsight Systems, include the following:

For ARMv7 binaries:

* DWARF information in ELF sections: `.debug_frame`, `.zdebug_frame`, `.eh_frame`, `.eh_frame_hdr`. This information is the most precise. `.zdebug_frame` is a compressed version of `.debug_frame`, so at most one of them is typically present. `.eh_frame_hdr` is a companion section for `.eh_frame` and might be absent.

  Compiler flag: `-g`.
* Exception handling information in EHABI format provided in `.ARM.exidx` and `.ARM.extab` ELF sections. `.ARM.extab` might be absent if all information is compact enough to be encoded into `.ARM.exidx`.

  Compiler flag: `-funwind-tables`.
* Frame pointers (built into the `.text` section).

  Compiler flag: `-fno-omit-frame-pointer`.

For Aarch64 binaries:

* DWARF information in ELF sections: `.debug_frame`, `.zdebug_frame`, `.eh_frame`, `.eh_frame_hdr`. See additional comments above.

  Compiler flag: `-g`.
* Frame pointers (built into the `.text` section).

  Compiler flag: `-fno-omit-frame-pointer`.

The following ELF sections should be considered empty if they have size of 4 bytes: `.debug_frame`, `.eh_frame`, `.ARM.exidx`. In this case, these sections only contain termination records and no useful information.

For GCC, use the following compiler invocation to see which compiler flags are enabled in your toolchain by default (for example, to check if `-funwind-tables` is enabled by default):

```
$ gcc -Q --help=common
```

For GCC and Clang, add `-###` to the compiler invocation command to see which compiler flags are actually being used.

Since EHABI and DWARF information is compiled on per-unit basis (every `.cpp` or `.c` file, as well as every static library, can be built with or without this information), presence of the ELF sections does not guarantee that every function has necessary unwind information.

Frame pointers are required by the Aarch64 Procedure Call Standard. Adding frame pointers slows down execution time, but in most cases the difference is negligible.

<a id="debug-versions-of-elf-files"></a>
### Debug Versions of ELF Files

Often, after a binary is built, especially if it is built with debug information (`-g` compiler flag), it gets stripped before deploying or installing. In this case, ELF sections that contain useful information, such as non-export function names or unwind information, can get stripped as well.

One solution is to deploy or install the original unstripped library instead of the stripped one, but in many cases this would be inconvenient. Nsight Systems can use missing information from alternative locations.

For target devices with Ubuntu, see [Debug Symbol Packages](https://wiki.ubuntu.com/Debug_Symbol_packages). These packages typically install debug ELF files with `/usr/lib/debug` prefix. Nsight Systems can find debug libraries there, and if it matches the original library (e.g., the built-in `BuildID` is the same), it will be picked up and used to provide symbol names and unwind information.

Many packages have debug companions in the same repository and can be directly installed with APT (`apt-get`). Look for packages with the `-dbg` suffix. For other packages, refer to the [Debug Symbol Packages](https://wiki.ubuntu.com/Debug_Symbol_packages) wiki page on how to add the debs package repository. After setting up the repository and running apt-get update, look for packages with `-dbgsym` suffix.

To verify that a debug version of a library has been picked up and downloaded from the target device, look in the **Module Summary** section of **Analysis Summary**:

> ![Debug library has been used](https://archive.docs.nvidia.com/nsight-systems/2024.3/_images/debug-library-used.png)

<a id="logging"></a>
## Logging

To enable logging on the host, refer to this config file:

```
host-linux-x64/nvlog.config.template
```

When reporting any bugs please include the build version number as described in the **Help → About** dialog. If possible, attach log files and report (`.nsys-rep`) files, as they already contain necessary version information.

<a id="verbose-remote-logging-on-linux-targets"></a>
### Verbose Remote Logging on Linux Targets

Verbose logging is available when connecting to a Linux-based device from the GUI on the host. This extra debug information is not available when launching via the command line. Nsight Systems installs its executable and library files into the following directory:

```
/opt/nvidia/nsight_systems/
```

To enable verbose logging on the target device, when launched from the host, follow these steps:

1. Close the host application.
2. Restart the target device.
3. Place `nvlog.config` from host directory to the `/opt/nvidia/nsight_systems` directory on target.
4. From SSH console, launch the following command:

   ```
   sudo /opt/nvidia/nsight_systems/nsys --daemon --debug
   ```
5. Start the host application and connect to the target device.

Logs on the target devices are collected into this file (if enabled):

```
nsys.log
```

in the directory where `nsys` command was launched.

Please note that in some cases, debug logging can significantly slow down the profiler.

<a id="verbose-cli-logging-on-linux-targets"></a>
### Verbose CLI Logging on Linux Targets

To enable verbose logging of the Nsight Systems CLI and the target application’s injection behavior:

1. In the target-linux-x64 directory, rename the nvlog.config.template file to nvlog.config.

Inside that file, change the line

```
$ }}{{{}nsys-ui.log
```

 to

```
$ }}{{{}nsys-agent.log
```

1. Run a collection and the `target-linux.x64` directory should include a file named `nsys-agent.log`.

Please note that in some cases, debug logging can significantly slow down the profiler.

<a id="verbose-logging-on-windows-targets"></a>
### Verbose Logging on Windows Targets

Verbose logging is available when connecting to a Windows-based device from the GUI on the host. Nsight Systems installs its executable and library files into the following directory by default:

```
C:\Program Files\NVIDIA Corporation\Nsight Systems 2023.3
```

To enable verbose logging on the target device, when launched from the host, follow these steps:

1. Close the host application.
2. Terminate the `nsys` process.
3. Place `nvlog.config` from host directory next to Nsight Systems Windows agent on the target device

   * Local Windows target:

     ```
     C:\Program Files\NVIDIA Corporation\Nsight Systems 2023.3\target-windows-x64
     ```
   * Remote Windows target:

     ```
     C:\Users\<user name>\AppData\Local\Temp\nvidia\nsight_systems
     ```
4. Start the host application and connect to the target device.

Logs on the target devices are collected into this file (if enabled):

```
nsight-sys.log
```

in the same directory as Nsight Systems Windows agent.

Please note that in some cases debug logging can significantly slow down the profiler.
