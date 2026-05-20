<a id="adding-your-own-collection-to-a-report"></a>
# Adding Your Own Collection to a Report

Nsight Systems allows the user to add additional information to a report file
for display with other Nsight Systems options.

<a id="nsight-systems-plugins"></a>

<a id="nsight-systems-plugins-preview"></a>
## Nsight Systems Plugins (Preview)

The Nsight Systems plugin system allows you to take your process that collects
data and run it at the same time as all the other Nsight Systems features.

In order to do this:

* Instrument your collection process with NVTX, consider using the NVTX Payloads
  or Counters extension to get the maximum information from the system.
* Add that process into the plugin directory in your Nsight Systems host
  installation.
* Write a plugin manifest file detailing the name and options for this process

Once that is done you will be able to call your collection process directly from
the Nsight Systems CLI and the given flags and arguments will be passed to your
process:

```
nsys profile --enable name,flag1,arg2=val1,arg3=val2,...,valN
```

See the section on the [Amazon AWS Elastic Fabric Adapter (EFA)
Network Counters](23-network-communication-profiling.md#aws-efa-plugin) for an example.

<a id="import-nvtxt"></a>
## Import NVTXT

**ImportNvtxt** is an utility which allows conversion of a
[NVTXT](https://docs.nvidia.com/gameworks/index.html#gameworkslibrary/nvtx/analysis_nvtxt_file_extension.htm)
file to a Nsight Systems report file (\*.nsys-rep) or to merge it with an
existing report file.

**Note**: NvtxtImport supports custom **TimeBase** values. Only these values are
supported:

* **Manual** — timestamps are set using absolute values.
* **Relative** — timestamps are set using relative values with regards to
  report file which is being merged with nvtxt file.
* **ClockMonotonicRaw** — timestamps values in nvtxt file are considered to be
  gathered on the same target as the report file which is to be merged with
  nvtxt using `clock_gettime(CLOCK_MONOTONIC_RAW, ...)` call.
* **CNTVCT** — timestamps values in nvtxt file are considered to be gathered
  :   on the same target as the report file which is to be merged with nvtxt using
      CNTVCT values.

You can get usage info via help message:

Print help message:

```
-h [ --help ]
```

Show information about report file:

```
--cmd info -i [--input] arg
```

Create report file from existing nvtxt file:

```
--cmd create -n [--nvtxt] arg -o [--output] arg [-m [--mode] mode_name mode_args] [--target <Hw:Vm>] [--update_report_time]
```

Merge nvtxt file to existing report file:

```
--cmd merge -i [--input] arg -n [--nvtxt] arg -o [--output] arg [-m [--mode] mode_name mode_args] [--target <Hw:Vm>] [--update_report_time]
```

Modes description:

* lerp - Insert with linear interpolation

  ```
  --mode lerp --ns_a arg --ns_b arg [--nvtxt_a arg --nvtxt_b arg]
  ```
* lin - insert with linear equation

  ```
  --mode lin  --ns_a arg --freq arg [--nvtxt_a arg]
  ```

Modes’ parameters:

* `ns_a` - a nanoseconds value
* `ns_b` - a nanoseconds value (greater than `ns_a`)
* `nvtxt_a` - an nvtxt file’s time unit value corresponding to `ns_a` nanoseconds
* `nvtxt_b` - an nvtxt file’s time unit value corresponding to `ns_b` nanoseconds
* `freq` - the nvtxt file’s timer frequency
* `--target <Hw:Vm>` - specify target id, e.g. `--target 0:1`
* `--update_report_time` - prolong report’s profiling session time while
  :   merging if needed. Without this option all events outside the profiling
      session time window will be skipped during merging.
