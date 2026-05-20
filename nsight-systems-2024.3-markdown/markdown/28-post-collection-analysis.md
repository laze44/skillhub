<a id="post-collection-analysis"></a>
# Post-Collection Analysis

Once you have profiled using Nsight Systems there are many options for analyzing the collected data as well as to output it in various formats. These options are available from the CLI or the GUI

<a id="available-export-formats"></a>
## Available Export Formats

<a id="sqlite-schema-reference"></a>
### SQLite Schema Reference

Nsight Systems has the ability to export SQLite database files from the .nsys-rep
results file. From the CLI, use `nsys export`. From the GUI, call
`File->Export...`.

**Note:** The .nsys-rep report format is the only data format for Nsight Systems
that should be considered forward compatible. The SQLite schema can and will
change in the future.

The schema for a concrete database can be obtained with the sqlite3 tool
built-in command `.schema`. The sqlite3 tool can be located in the Target or
Host directory of your Nsight Systems installation.

**Note:** Currently tables are created lazily, and therefore not every table
described in the documentation will be present in a particular database. This
will change in a future version of the product. If you want a full schema of all
possible tables, use `nsys export --lazy=false` during export phase.

Currently, a table is created for each data type in the exported database. Since
usage patterns for exported data may vary greatly and no default use cases have
been established, no indexes or extra constraints are created. Instead, refer to
the SQLite Examples section for a list of common recipes. This may change in a
future version of the product.

To check the version of your exported SQLite file, check the value of
`EXPORT_SCHEMA_VERSION` in the `META_DATA_EXPORT` table. The schema version
is a common three-value major/minor/micro version number. The first value, or
major value, indicates the overall format of the database, and is only changed
if there is a major re-write or re-factor of the entire database format. It is
assumed that if the major version changes, all scripts or queries will break.
The middle, or minor, version is changed anytime there is a more localized, but
potentially breaking change, such as renaming an existing column, or changing
the type of an existing column. The last, or micro version is changed any time
there are additions, such as a new table or column, that should not introduce
any breaking change when used with well-written, best-practices queries.

This is the schema as of the 2024.2 release, schema version 3.11.0.

```
 CREATE TABLE StringIds (
     -- Consolidation of repetitive string values.

     id                          INTEGER   NOT NULL   PRIMARY KEY,      -- ID reference value.
     value                       TEXT      NOT NULL                     -- String value.
 );
CREATE TABLE ANALYSIS_FILE (
    -- Analysis file content

    id                          INTEGER   NOT NULL   PRIMARY KEY,      -- ID reference value.
    filename                    TEXT      NOT NULL,                    -- File path
    content                     TEXT      NOT NULL,                    -- File content
    globalPid                   INTEGER   NOT NULL                     -- Serialized GlobalId.
 );
 CREATE TABLE ThreadNames (
     nameId                      INTEGER   NOT NULL,                    -- REFERENCES StringIds(id) -- Thread name
     priority                    INTEGER,                               -- Priority of the thread.
     globalTid                   INTEGER                                -- Serialized GlobalId.
 );
 CREATE TABLE ProcessStreams (
     globalPid                   INTEGER   NOT NULL,                    -- Serialized GlobalId.
     filenameId                  INTEGER   NOT NULL,                    -- REFERENCES StringIds(id) -- File name
     contentId                   INTEGER   NOT NULL                     -- REFERENCES StringIds(id) -- Stream content
 );
 CREATE TABLE TARGET_INFO_SYSTEM_ENV (
     globalVid                   INTEGER,                               -- Serialized GlobalId.
     devStateName                TEXT      NOT NULL,                    -- Device state name.
     name                        TEXT      NOT NULL,                    -- Property name.
     nameEnum                    INTEGER   NOT NULL,                    -- Property enum value.
     value                       TEXT      NOT NULL                     -- Property value.
 );
 CREATE TABLE TARGET_INFO_NIC_INFO (
     globalId                    INTEGER,                               -- Device state globalId
     stateName                   TEXT      NOT NULL,                    -- Device state name
     nicId                       INTEGER   NOT NULL,                    -- Network interface Id.
     name                        TEXT      NOT NULL,                    -- Network interface name
     deviceId                    INTEGER   NOT NULL,                    -- REFERENCES ENUM_NET_DEVICE_ID(id)
     vendorId                    INTEGER   NOT NULL,                    -- REFERENCES ENUM_NET_VENDOR_ID(id)
     linkLayer                   INTEGER   NOT NULL                     -- REFERENCES ENUM_NET_LINK_TYPE(id)
 );
 CREATE TABLE NIC_ID_MAP (
    -- Map between NIC info nicId and NIC metric globalId

    nicId                       INTEGER   NOT NULL,                    -- REFERENCES TARGET_INFO_NIC_INFO(nicId)
    globalId                    INTEGER   NOT NULL                     -- REFERENCES NET_NIC_METRIC(globalId)
 );
 CREATE TABLE TARGET_INFO_SESSION_START_TIME (
     utcEpochNs                  INTEGER,                               -- UTC Epoch timestamp at start of the capture (ns).
     utcTime                     TEXT,                                  -- Start of the capture in UTC.
     localTime                   TEXT                                   -- Start of the capture in local time of target.
 );
 CREATE TABLE ANALYSIS_DETAILS (
     -- Details about the analysis session.

     globalVid                   INTEGER   NOT NULL,                    -- Serialized GlobalId.
     duration                    INTEGER   NOT NULL,                    -- The total time span of the entire trace (ns).
     startTime                   INTEGER   NOT NULL,                    -- Trace start timestamp in nanoseconds.
     stopTime                    INTEGER   NOT NULL                     -- Trace stop timestamp in nanoseconds.
 );
 CREATE TABLE PMU_EVENT_REQUESTS (
     -- PMU event requests

     id                          INTEGER   NOT NULL,                    -- PMU event request.
     eventid                     INTEGER,                               -- PMU counter event id.
     source                      INTEGER   NOT NULL,                    -- REFERENCES ENUM_PMU_EVENT_SOURCE(id)
     unit_type                   INTEGER   NOT NULL,                    -- REFERENCES ENUM_PMU_UNIT_TYPE(id)
     event_name                  TEXT,                                  -- PMU counter unique name

     PRIMARY KEY (id)
 );
 CREATE TABLE TARGET_INFO_GPU (
     vmId                        INTEGER   NOT NULL,                    -- Serialized GlobalId.
     id                          INTEGER   NOT NULL,                    -- Device ID.
     name                        TEXT,                                  -- Device name.
     busLocation                 TEXT,                                  -- PCI bus location.
     isDiscrete                  INTEGER,                               -- True if discrete, false if integrated.
     l2CacheSize                 INTEGER,                               -- Size of L2 cache (B).
     totalMemory                 INTEGER,                               -- Total amount of memory on the device (B).
     memoryBandwidth             INTEGER,                               -- Amount of memory transferred (B).
     clockRate                   INTEGER,                               -- Clock frequency (Hz).
     smCount                     INTEGER,                               -- Number of multiprocessors on the device.
     pwGpuId                     INTEGER,                               -- PerfWorks GPU ID.
     uuid                        TEXT,                                  -- Device UUID.
     luid                        INTEGER,                               -- Device LUID.
     chipName                    TEXT,                                  -- Chip name.
     cuDevice                    INTEGER,                               -- CUDA device ID.
     ctxswDevPath                TEXT,                                  -- GPU context switch device node path.
     ctrlDevPath                 TEXT,                                  -- GPU control device node path.
     revision                    INTEGER,                               -- Revision number.
     nodeMask                    INTEGER,                               -- Device node mask.
     constantMemory              INTEGER,                               -- Memory available on device for __constant__ variables (B).
     maxIPC                      INTEGER,                               -- Maximum instructions per count.
     maxRegistersPerBlock        INTEGER,                               -- Maximum number of 32-bit registers available per block.
     maxShmemPerBlock            INTEGER,                               -- Maximum optin shared memory per block.
     maxShmemPerBlockOptin       INTEGER,                               -- Maximum optin shared memory per block.
     maxShmemPerSm               INTEGER,                               -- Maximum shared memory available per multiprocessor (B).
     maxRegistersPerSm           INTEGER,                               -- Maximum number of 32-bit registers available per multiprocessor.
     threadsPerWarp              INTEGER,                               -- Warp size in threads.
     asyncEngines                INTEGER,                               -- Number of asynchronous engines.
     maxWarpsPerSm               INTEGER,                               -- Maximum number of warps per multiprocessor.
     maxBlocksPerSm              INTEGER,                               -- Maximum number of blocks per multiprocessor.
     maxThreadsPerBlock          INTEGER,                               -- Maximum number of threads per block.
     maxBlockDimX                INTEGER,                               -- Maximum X-dimension of a block.
     maxBlockDimY                INTEGER,                               -- Maximum Y-dimension of a block.
     maxBlockDimZ                INTEGER,                               -- Maximum Z-dimension of a block.
     maxGridDimX                 INTEGER,                               -- Maximum X-dimension of a grid.
     maxGridDimY                 INTEGER,                               -- Maximum Y-dimension of a grid.
     maxGridDimZ                 INTEGER,                               -- Maximum Z-dimension of a grid.
     computeMajor                INTEGER,                               -- Major compute capability version number.
     computeMinor                INTEGER,                               -- Minor compute capability version number.
     smMajor                     INTEGER,                               -- Major multiprocessor version number.
     smMinor                     INTEGER                                -- Minor multiprocessor version number.
 );
 CREATE TABLE TARGET_INFO_XMC_SPEC (
     vmId                        INTEGER   NOT NULL,                    -- Serialized GlobalId.
     clientId                    INTEGER   NOT NULL,                    -- Client ID.
     type                        TEXT      NOT NULL,                    -- Client type.
     name                        TEXT      NOT NULL,                    -- Client name.
     groupId                     TEXT      NOT NULL                     -- Client group ID.
 );
 CREATE TABLE TARGET_INFO_PROCESS (
     processId                   INTEGER   NOT NULL,                    -- Process ID.
     openGlVersion               TEXT      NOT NULL,                    -- OpenGL version.
     correlationId               INTEGER   NOT NULL,                    -- Correlation ID of the kernel.
     nameId                      INTEGER   NOT NULL                     -- REFERENCES StringIds(id) -- Function name
 );
 CREATE TABLE TARGET_INFO_NVTX_CUDA_DEVICE (
     name                        TEXT      NOT NULL,                    -- CUDA device name assigned using NVTX.
     hwId                        INTEGER   NOT NULL,                    -- Hardware ID.
     vmId                        INTEGER   NOT NULL,                    -- VM ID.
     deviceId                    INTEGER   NOT NULL                     -- Device ID.
 );
 CREATE TABLE TARGET_INFO_NVTX_CUDA_CONTEXT (
     name                        TEXT      NOT NULL,                    -- CUDA context name assigned using NVTX.
     hwId                        INTEGER   NOT NULL,                    -- Hardware ID.
     vmId                        INTEGER   NOT NULL,                    -- VM ID.
     processId                   INTEGER   NOT NULL,                    -- Process ID.
     deviceId                    INTEGER   NOT NULL,                    -- Device ID.
     contextId                   INTEGER   NOT NULL                     -- Context ID.
 );
 CREATE TABLE TARGET_INFO_NVTX_CUDA_STREAM (
     name                        TEXT      NOT NULL,                    -- CUDA stream name assigned using NVTX.
     hwId                        INTEGER   NOT NULL,                    -- Hardware ID.
     vmId                        INTEGER   NOT NULL,                    -- VM ID.
     processId                   INTEGER   NOT NULL,                    -- Process ID.
     deviceId                    INTEGER   NOT NULL,                    -- Device ID.
     contextId                   INTEGER   NOT NULL,                    -- Context ID.
     streamId                    INTEGER   NOT NULL                     -- Stream ID.
 );
 CREATE TABLE TARGET_INFO_CUDA_CONTEXT_INFO (
     nullStreamId                INTEGER   NOT NULL,                    -- Stream ID.
     hwId                        INTEGER   NOT NULL,                    -- Hardware ID.
     vmId                        INTEGER   NOT NULL,                    -- VM ID.
     processId                   INTEGER   NOT NULL,                    -- Process ID.
     deviceId                    INTEGER   NOT NULL,                    -- Device ID.
     contextId                   INTEGER   NOT NULL,                    -- Context ID.
     parentContextId             INTEGER,                               -- For green context, this is the parent context id.
     isGreenContext              INTEGER                                -- Is this a Green Context?
 );
 CREATE TABLE TARGET_INFO_CUDA_STREAM (
     streamId                    INTEGER   NOT NULL,                    -- Stream ID.
     hwId                        INTEGER   NOT NULL,                    -- Hardware ID.
     vmId                        INTEGER   NOT NULL,                    -- VM ID.
     processId                   INTEGER   NOT NULL,                    -- Process ID.
     contextId                   INTEGER   NOT NULL,                    -- Context ID.
     priority                    INTEGER   NOT NULL,                    -- Priority of the stream.
     flag                        INTEGER   NOT NULL                     -- REFERENCES ENUM_CUPTI_STREAM_TYPE(id)
 );
 CREATE TABLE TARGET_INFO_WDDM_CONTEXTS (
     context                     INTEGER   NOT NULL,
     engineType                  INTEGER   NOT NULL,
     nodeOrdinal                 INTEGER   NOT NULL,
     friendlyName                TEXT      NOT NULL
 );
 CREATE TABLE TARGET_INFO_PERF_COUNTER (
     counterId                   INTEGER   NOT NULL,                    -- Counter ID value
     name                        TEXT      NOT NULL,                    -- Counter name
     description                 TEXT      NOT NULL,                    -- Counter description
     unit                        TEXT      NOT NULL                     -- Counter measurement unit
 );
 CREATE TABLE TARGET_INFO_NETWORK_METRICS (
     metricsListId               INTEGER   NOT NULL,                    -- Metric list ID
     metricsIdx                  INTEGER   NOT NULL,                    -- List index of metric
     name                        TEXT      NOT NULL,                    -- Name of metric
     description                 TEXT      NOT NULL,                    -- Description of metric
     unit                        TEXT      NOT NULL                     -- Measurement unit of metric
 );
 CREATE TABLE META_DATA_CAPTURE (
     -- information about nsys capture parameters

     name                        TEXT      NOT NULL,                    -- Name of meta-data record
     value                       TEXT                                   -- Value of meta-data record
 );
 CREATE TABLE META_DATA_EXPORT (
     -- information about nsys export process

     name                        TEXT      NOT NULL,                    -- Name of meta-data record
     value                       TEXT                                   -- Value of meta-data record
 );
 CREATE TABLE ENUM_NSYS_EVENT_TYPE (
     -- Nsys event type labels

     id                          INTEGER   NOT NULL   PRIMARY KEY,      -- Enum numerical value
     name                        TEXT,                                  -- Enum symbol name
     label                       TEXT                                   -- Enum human name
 );
 CREATE TABLE ENUM_NSYS_EVENT_CLASS (
     -- Nsys event class labels

     id                          INTEGER   NOT NULL   PRIMARY KEY,      -- Enum numerical value
     name                        TEXT,                                  -- Enum symbol name
     label                       TEXT                                   -- Enum human name
 );
 CREATE TABLE ENUM_GPU_CTX_SWITCH (
     -- GPU context switch labels

     id                          INTEGER   NOT NULL   PRIMARY KEY,      -- Enum numerical value
     name                        TEXT,                                  -- Enum symbol name
     label                       TEXT                                   -- Enum human name
 );
 CREATE TABLE ENUM_CUDA_MEMCPY_OPER (
     -- CUDA memcpy operation labels

     id                          INTEGER   NOT NULL   PRIMARY KEY,      -- Enum numerical value
     name                        TEXT,                                  -- Enum symbol name
     label                       TEXT                                   -- Enum human name
 );
 CREATE TABLE ENUM_CUDA_MEM_KIND (
     -- CUDA memory kind labels

     id                          INTEGER   NOT NULL   PRIMARY KEY,      -- Enum numerical value
     name                        TEXT,                                  -- Enum symbol name
     label                       TEXT                                   -- Enum human name
 );
 CREATE TABLE ENUM_CUDA_MEMPOOL_TYPE (
     -- CUDA mempool type labels

     id                          INTEGER   NOT NULL   PRIMARY KEY,      -- Enum numerical value
     name                        TEXT,                                  -- Enum symbol name
     label                       TEXT                                   -- Enum human name
 );
 CREATE TABLE ENUM_CUDA_MEMPOOL_OPER (
     -- CUDA mempool operation labels

     id                          INTEGER   NOT NULL   PRIMARY KEY,      -- Enum numerical value
     name                        TEXT,                                  -- Enum symbol name
     label                       TEXT                                   -- Enum human name
 );
 CREATE TABLE ENUM_CUDA_DEV_MEM_EVENT_OPER (
     -- CUDA device mem event operation labels

     id                          INTEGER   NOT NULL   PRIMARY KEY,      -- Enum numerical value
     name                        TEXT,                                  -- Enum symbol name
     label                       TEXT                                   -- Enum human name
 );
 CREATE TABLE ENUM_CUDA_KERNEL_LAUNCH_TYPE (
     -- CUDA kernel launch type labels

     id                          INTEGER   NOT NULL   PRIMARY KEY,      -- Enum numerical value
     name                        TEXT,                                  -- Enum symbol name
     label                       TEXT                                   -- Enum human name
 );
 CREATE TABLE ENUM_CUDA_SHARED_MEM_LIMIT_CONFIG (
     -- CUDA shared memory limit config labels

     id                          INTEGER   NOT NULL   PRIMARY KEY,      -- Enum numerical value
     name                        TEXT,                                  -- Enum symbol name
     label                       TEXT                                   -- Enum human name
 );
 CREATE TABLE ENUM_CUDA_UNIF_MEM_MIGRATION (
     -- CUDA unified memory migration cause labels

     id                          INTEGER   NOT NULL   PRIMARY KEY,      -- Enum numerical value
     name                        TEXT,                                  -- Enum symbol name
     label                       TEXT                                   -- Enum human name
 );
 CREATE TABLE ENUM_CUDA_UNIF_MEM_ACCESS_TYPE (
     -- CUDA unified memory access type labels

     id                          INTEGER   NOT NULL   PRIMARY KEY,      -- Enum numerical value
     name                        TEXT,                                  -- Enum symbol name
     label                       TEXT                                   -- Enum human name
 );
 CREATE TABLE ENUM_CUDA_FUNC_CACHE_CONFIG (
     -- CUDA function cache config labels

     id                          INTEGER   NOT NULL   PRIMARY KEY,      -- Enum numerical value
     name                        TEXT,                                  -- Enum symbol name
     label                       TEXT                                   -- Enum human name
 );
 CREATE TABLE ENUM_CUPTI_STREAM_TYPE (
     -- CUPTI stream type labels

     id                          INTEGER   NOT NULL   PRIMARY KEY,      -- Enum numerical value
     name                        TEXT,                                  -- Enum symbol name
     label                       TEXT                                   -- Enum human name
 );
 CREATE TABLE ENUM_CUPTI_SYNC_TYPE (
     -- CUPTI synchronization type labels

     id                          INTEGER   NOT NULL   PRIMARY KEY,      -- Enum numerical value
     name                        TEXT,                                  -- Enum symbol name
     label                       TEXT                                   -- Enum human name
 );
 CREATE TABLE ENUM_STACK_UNWIND_METHOD (
     -- Stack unwind method labels

     id                          INTEGER   NOT NULL   PRIMARY KEY,      -- Enum numerical value
     name                        TEXT,                                  -- Enum symbol name
     label                       TEXT                                   -- Enum human name
 );
 CREATE TABLE ENUM_SAMPLING_THREAD_STATE (
     -- Sampling thread state labels

     id                          INTEGER   NOT NULL   PRIMARY KEY,      -- Enum numerical value
     name                        TEXT,                                  -- Enum symbol name
     label                       TEXT                                   -- Enum human name
 );
 CREATE TABLE ENUM_OPENGL_DEBUG_SOURCE (
     -- OpenGL debug source labels

     id                          INTEGER   NOT NULL   PRIMARY KEY,      -- Enum numerical value
     name                        TEXT,                                  -- Enum symbol name
     label                       TEXT                                   -- Enum human name
 );
 CREATE TABLE ENUM_OPENGL_DEBUG_TYPE (
     -- OpenGL debug type labels

     id                          INTEGER   NOT NULL   PRIMARY KEY,      -- Enum numerical value
     name                        TEXT,                                  -- Enum symbol name
     label                       TEXT                                   -- Enum human name
 );
 CREATE TABLE ENUM_OPENGL_DEBUG_SEVERITY (
     -- OpenGL debug severity labels

     id                          INTEGER   NOT NULL   PRIMARY KEY,      -- Enum numerical value
     name                        TEXT,                                  -- Enum symbol name
     label                       TEXT                                   -- Enum human name
 );
 CREATE TABLE ENUM_VULKAN_PIPELINE_CREATION_FLAGS (
     -- Vulkan pipeline creation feedback flag labels

     id                          INTEGER   NOT NULL   PRIMARY KEY,      -- Enum numerical value
     name                        TEXT,                                  -- Enum symbol name
     label                       TEXT                                   -- Enum human name
 );
 CREATE TABLE ENUM_D3D12_HEAP_TYPE (
     -- D3D12 heap type labels

     id                          INTEGER   NOT NULL   PRIMARY KEY,      -- Enum numerical value
     name                        TEXT,                                  -- Enum symbol name
     label                       TEXT                                   -- Enum human name
 );
 CREATE TABLE ENUM_D3D12_PAGE_PROPERTY (
     -- D3D12 CPU page property labels

     id                          INTEGER   NOT NULL   PRIMARY KEY,      -- Enum numerical value
     name                        TEXT,                                  -- Enum symbol name
     label                       TEXT                                   -- Enum human name
 );
 CREATE TABLE ENUM_D3D12_HEAP_FLAGS (
     -- D3D12 heap flag labels

     id                          INTEGER   NOT NULL   PRIMARY KEY,      -- Enum numerical value
     name                        TEXT,                                  -- Enum symbol name
     label                       TEXT                                   -- Enum human name
 );
 CREATE TABLE ENUM_D3D12_CMD_LIST_TYPE (
     -- D3D12 command list type labels

     id                          INTEGER   NOT NULL   PRIMARY KEY,      -- Enum numerical value
     name                        TEXT,                                  -- Enum symbol name
     label                       TEXT                                   -- Enum human name
 );
 CREATE TABLE ENUM_OPENACC_DEVICE (
     -- OpenACC device type labels

     id                          INTEGER   NOT NULL   PRIMARY KEY,      -- Enum numerical value
     name                        TEXT,                                  -- Enum symbol name
     label                       TEXT                                   -- Enum human name
 );
 CREATE TABLE ENUM_OPENACC_EVENT_KIND (
     -- OpenACC event type labels

     id                          INTEGER   NOT NULL   PRIMARY KEY,      -- Enum numerical value
     name                        TEXT,                                  -- Enum symbol name
     label                       TEXT                                   -- Enum human name
 );
 CREATE TABLE ENUM_OPENMP_EVENT_KIND (
     -- OpenMP event kind labels

     id                          INTEGER   NOT NULL   PRIMARY KEY,      -- Enum numerical value
     name                        TEXT,                                  -- Enum symbol name
     label                       TEXT                                   -- Enum human name
 );
 CREATE TABLE ENUM_OPENMP_THREAD (
     -- OpenMP thread labels

     id                          INTEGER   NOT NULL   PRIMARY KEY,      -- Enum numerical value
     name                        TEXT,                                  -- Enum symbol name
     label                       TEXT                                   -- Enum human name
 );
 CREATE TABLE ENUM_OPENMP_DISPATCH (
     -- OpenMP dispatch labels

     id                          INTEGER   NOT NULL   PRIMARY KEY,      -- Enum numerical value
     name                        TEXT,                                  -- Enum symbol name
     label                       TEXT                                   -- Enum human name
 );
 CREATE TABLE ENUM_OPENMP_SYNC_REGION (
     -- OpenMP sync region labels

     id                          INTEGER   NOT NULL   PRIMARY KEY,      -- Enum numerical value
     name                        TEXT,                                  -- Enum symbol name
     label                       TEXT                                   -- Enum human name
 );
 CREATE TABLE ENUM_OPENMP_WORK (
     -- OpenMP work labels

     id                          INTEGER   NOT NULL   PRIMARY KEY,      -- Enum numerical value
     name                        TEXT,                                  -- Enum symbol name
     label                       TEXT                                   -- Enum human name
 );
 CREATE TABLE ENUM_OPENMP_MUTEX (
     -- OpenMP mutex labels

     id                          INTEGER   NOT NULL   PRIMARY KEY,      -- Enum numerical value
     name                        TEXT,                                  -- Enum symbol name
     label                       TEXT                                   -- Enum human name
 );
 CREATE TABLE ENUM_OPENMP_TASK_FLAG (
     -- OpenMP task flags labels

     id                          INTEGER   NOT NULL   PRIMARY KEY,      -- Enum numerical value
     name                        TEXT,                                  -- Enum symbol name
     label                       TEXT                                   -- Enum human name
 );
 CREATE TABLE ENUM_OPENMP_TASK_STATUS (
     -- OpenMP task status labels

     id                          INTEGER   NOT NULL   PRIMARY KEY,      -- Enum numerical value
     name                        TEXT,                                  -- Enum symbol name
     label                       TEXT                                   -- Enum human name
 );
 CREATE TABLE ENUM_SLI_TRANSER (
     -- OpenMP task status labels

     id                          INTEGER   NOT NULL   PRIMARY KEY,      -- Enum numerical value
     name                        TEXT,                                  -- Enum symbol name
     label                       TEXT                                   -- Enum human name
 );
 CREATE TABLE ENUM_DXGI_FORMAT (
     -- DXGI image format labels

     id                          INTEGER   NOT NULL   PRIMARY KEY,      -- Enum numerical value
     name                        TEXT,                                  -- Enum symbol name
     label                       TEXT                                   -- Enum human name
 );
 CREATE TABLE ENUM_NVDRIVER_EVENT_ID (
     -- NV-Driver event it labels

     id                          INTEGER   NOT NULL   PRIMARY KEY,      -- Enum numerical value
     name                        TEXT,                                  -- Enum symbol name
     label                       TEXT                                   -- Enum human name
 );
 CREATE TABLE ENUM_WDDM_PAGING_QUEUE_TYPE (
     -- WDDM paging queue type labels

     id                          INTEGER   NOT NULL   PRIMARY KEY,      -- Enum numerical value
     name                        TEXT,                                  -- Enum symbol name
     label                       TEXT                                   -- Enum human name
 );
 CREATE TABLE ENUM_WDDM_PACKET_TYPE (
     -- WDDM packet type labels

     id                          INTEGER   NOT NULL   PRIMARY KEY,      -- Enum numerical value
     name                        TEXT,                                  -- Enum symbol name
     label                       TEXT                                   -- Enum human name
 );
 CREATE TABLE ENUM_WDDM_ENGINE_TYPE (
     -- WDDM engine type labels

     id                          INTEGER   NOT NULL   PRIMARY KEY,      -- Enum numerical value
     name                        TEXT,                                  -- Enum symbol name
     label                       TEXT                                   -- Enum human name
 );
 CREATE TABLE ENUM_WDDM_INTERRUPT_TYPE (
     -- WDDM DMA interrupt type labels

     id                          INTEGER   NOT NULL   PRIMARY KEY,      -- Enum numerical value
     name                        TEXT,                                  -- Enum symbol name
     label                       TEXT                                   -- Enum human name
 );
 CREATE TABLE ENUM_WDDM_VIDMM_OP_TYPE (
     -- WDDM VidMm operation type labels

     id                          INTEGER   NOT NULL   PRIMARY KEY,      -- Enum numerical value
     name                        TEXT,                                  -- Enum symbol name
     label                       TEXT                                   -- Enum human name
 );
 CREATE TABLE ENUM_NET_LINK_TYPE (
     -- NIC link layer labels

     id                          INTEGER   NOT NULL   PRIMARY KEY,      -- Enum numerical value
     name                        TEXT,                                  -- Enum symbol name
     label                       TEXT                                   -- Enum human name
 );
 CREATE TABLE ENUM_NET_DEVICE_ID (
     -- NIC PCIe device id labels

     id                          INTEGER   NOT NULL   PRIMARY KEY,      -- Enum numerical value
     name                        TEXT,                                  -- Enum symbol name
     label                       TEXT                                   -- Enum human name
 );
 CREATE TABLE ENUM_NET_VENDOR_ID (
     -- NIC PCIe vendor id labels

     id                          INTEGER   NOT NULL   PRIMARY KEY,      -- Enum numerical value
     name                        TEXT,                                  -- Enum symbol name
     label                       TEXT                                   -- Enum human name
 );
 CREATE TABLE ENUM_ETW_MEMORY_TRANSFER_TYPE (
     -- memory transfer type labels

     id                          INTEGER   NOT NULL   PRIMARY KEY,      -- Enum numerical value
     name                        TEXT,                                  -- Enum symbol name
     label                       TEXT                                   -- Enum human name
 );
 CREATE TABLE ENUM_PMU_EVENT_SOURCE (
     -- PMU event source labels

     id                          INTEGER   NOT NULL   PRIMARY KEY,      -- Enum numerical value.
     name                        TEXT,                                  -- Enum symbol name.
     label                       TEXT                                   -- Enum human name.
 );
 CREATE TABLE ENUM_PMU_UNIT_TYPE (
     -- PMU unit type labels

     id                          INTEGER   NOT NULL   PRIMARY KEY,      -- Enum numerical value.
     name                        TEXT,                                  -- Enum symbol name.
     label                       TEXT                                   -- Enum human name.
 );
 CREATE TABLE ENUM_VIDEO_ENGINE_TYPE (
     -- Video engine type id labels

     id                          INTEGER   NOT NULL   PRIMARY KEY,      -- Enum numerical value.
     name                        TEXT,                                  -- Enum symbol name.
     label                       TEXT                                   -- Enum human name.
 );
 CREATE TABLE ENUM_VIDEO_ENGINE_CODEC (
     -- Video engine codec labels

     id                          INTEGER   NOT NULL   PRIMARY KEY,      -- Enum numerical value.
     name                        TEXT,                                  -- Enum symbol name.
     label                       TEXT                                   -- Enum human name.
 );
 CREATE TABLE ENUM_DIAGNOSTIC_SEVERITY_LEVEL (
     -- Diagnostic message severity level labels

     id                          INTEGER   NOT NULL   PRIMARY KEY,      -- Enum numerical value.
     name                        TEXT,                                  -- Enum symbol name.
     label                       TEXT                                   -- Enum human name.
 );
 CREATE TABLE ENUM_DIAGNOSTIC_SOURCE_TYPE (
     -- Diagnostic message source type labels

     id                          INTEGER   NOT NULL   PRIMARY KEY,      -- Enum numerical value.
     name                        TEXT,                                  -- Enum symbol name.
     label                       TEXT                                   -- Enum human name.
 );
 CREATE TABLE ENUM_DIAGNOSTIC_TIMESTAMP_SOURCE (
     -- Diagnostic message timestamp source lables

     id                          INTEGER   NOT NULL   PRIMARY KEY,      -- Enum numerical value.
     name                        TEXT,                                  -- Enum symbol name.
     label                       TEXT                                   -- Enum human name.
 );
 CREATE TABLE GENERIC_EVENT_SOURCES (
     sourceId                    INTEGER   NOT NULL   PRIMARY KEY,      -- Serialized GlobalId.
     data                        TEXT      NOT NULL                     -- JSON encoded generic event source description.
 );
 CREATE TABLE GENERIC_EVENT_TYPES (
     typeId                      INTEGER   NOT NULL   PRIMARY KEY,      -- Serialized GlobalId.
     sourceId                    INTEGER   NOT NULL,                    -- REFERENCES GENERIC_EVENT_SOURCES(sourceId)
     data                        TEXT      NOT NULL                     -- JSON encoded generic event type description.
 );
 CREATE TABLE GENERIC_EVENTS (
     -- Events for which the schema is known only at the run-time.

     rawTimestamp                INTEGER   NOT NULL,                    -- Raw event timestamp recorded during profiling.
     timestamp                   INTEGER,                               -- Event timestamp converted to the profiling session timeline.
     typeId                      INTEGER   NOT NULL,                    -- REFERENCES GENERIC_EVENT_TYPES(typeId)
     data                        TEXT      NOT NULL                     -- JSON encoded event data.
 );
 CREATE TABLE ETW_PROVIDERS (
     -- Names and identifiers of ETW providers captured in the report.

     providerId                  INTEGER   NOT NULL   PRIMARY KEY,      -- Provider ID.
     providerNameId              INTEGER   NOT NULL,                    -- REFERENCES StringIds(id) -- Provider name
     guid                        TEXT      NOT NULL                     -- ETW Provider GUID.
 );
 CREATE TABLE ETW_TASKS (
     -- Names and identifiers of ETW tasks captured in the report.

     taskNameId                  INTEGER   NOT NULL,                    -- REFERENCES StringIds(id) -- Task name
     taskId                      INTEGER   NOT NULL,                    -- The event task ID.
     providerId                  INTEGER   NOT NULL                     -- Provider ID.
 );
 CREATE TABLE ETW_EVENTS (
     -- Raw ETW events captured in the report.

     timestamp                   INTEGER   NOT NULL,                    -- Event start timestamp (ns).
     processId                   INTEGER,                               -- Process ID.
     threadId                    INTEGER,                               -- Thread ID.
     providerId                  INTEGER   NOT NULL,                    -- Provider ID.
     taskId                      INTEGER   NOT NULL,                    -- The event task ID.
     eventId                     INTEGER   NOT NULL,                    -- Event ID.
     version                     INTEGER   NOT NULL,                    -- The event version.
     opcode                      INTEGER,                               -- The event opcode.
     data                        TEXT      NOT NULL                     -- JSON encoded event data.
 );
 CREATE TABLE TARGET_INFO_GPU_METRICS (
     -- GPU Metrics, metric names and ids.

     typeId                      INTEGER   NOT NULL,                    -- REFERENCES GENERIC_EVENT_TYPES(typeId)
     sourceId                    INTEGER   NOT NULL,                    -- REFERENCES GENERIC_EVENT_SOURCES(sourceId)
     typeName                    TEXT      NOT NULL,                    -- Name of event type.
     metricId                    INTEGER   NOT NULL,                    -- Id of metric in event; not assumed to be stable.
     metricName                  TEXT      NOT NULL                     -- Definitive name of metric.
 );
 CREATE TABLE GPU_METRICS (
     -- GPU Metrics, events and values.

     timestamp                   INTEGER,                               -- Event timestamp (ns).
     typeId                      INTEGER   NOT NULL,                    -- REFERENCES TARGET_INFO_GPU_METRICS(typeId) and GENERIC_EVENT_TYPES(typeId)
     metricId                    INTEGER   NOT NULL,                    -- REFERENCES TARGET_INFO_GPU_METRICS(metricId)
     value                       INTEGER   NOT NULL                     -- Counter data value
 );
 CREATE TABLE MPI_COMMUNICATORS (
     -- Identification of MPI communication groups.

     rank                        INTEGER,                               -- Active MPI rank
     timestamp                   INTEGER,                               -- Time of MPI communicator creation.
     commHandle                  INTEGER,                               -- MPI communicator handle
     parentHandle                INTEGER,                               -- MPI communicator handle
     localRank                   INTEGER,                               -- Local MPI rank in a communicator.
     size                        INTEGER,                               -- MPI communicator size.
     groupRoot                   INTEGER,                               -- Root rank (global) in MPI communicator.
     groupRootUid                INTEGER,                               -- Group root's communicator ID.
     members                     TEXT                                   -- MPI communicator members (index is global rank).
 );
 CREATE TABLE CUPTI_ACTIVITY_KIND_MEMCPY (
     start                       INTEGER   NOT NULL,                    -- Event start timestamp (ns).
     end                         INTEGER   NOT NULL,                    -- Event end timestamp (ns).
     deviceId                    INTEGER   NOT NULL,                    -- Device ID.
     contextId                   INTEGER   NOT NULL,                    -- Context ID.
     streamId                    INTEGER   NOT NULL,                    -- Stream ID.
     correlationId               INTEGER,                               -- REFERENCES CUPTI_ACTIVITY_KIND_RUNTIME(correlationId)
     globalPid                   INTEGER,                               -- Serialized GlobalId.
     bytes                       INTEGER   NOT NULL,                    -- Number of bytes transferred (B).
     copyKind                    INTEGER   NOT NULL,                    -- REFERENCES ENUM_CUDA_MEMCPY_OPER(id)
     deprecatedSrcId             INTEGER,                               -- Deprecated, use srcDeviceId instead.
     srcKind                     INTEGER,                               -- REFERENCES ENUM_CUDA_MEM_KIND(id)
     dstKind                     INTEGER,                               -- REFERENCES ENUM_CUDA_MEM_KIND(id)
     srcDeviceId                 INTEGER,                               -- Source device ID.
     srcContextId                INTEGER,                               -- Source context ID.
     dstDeviceId                 INTEGER,                               -- Destination device ID.
     dstContextId                INTEGER,                               -- Destination context ID.
     migrationCause              INTEGER,                               -- REFERENCES ENUM_CUDA_UNIF_MEM_MIGRATION(id)
     graphNodeId                 INTEGER,                               -- REFERENCES CUDA_GRAPH_NODE_EVENTS(graphNodeId)
     virtualAddress              INTEGER                                -- Virtual base address of the page/s being transferred.
 );
 CREATE TABLE CUPTI_ACTIVITY_KIND_MEMSET (
     start                       INTEGER   NOT NULL,                    -- Event start timestamp (ns).
     end                         INTEGER   NOT NULL,                    -- Event end timestamp (ns).
     deviceId                    INTEGER   NOT NULL,                    -- Device ID.
     contextId                   INTEGER   NOT NULL,                    -- Context ID.
     streamId                    INTEGER   NOT NULL,                    -- Stream ID.
     correlationId               INTEGER,                               -- REFERENCES CUPTI_ACTIVITY_KIND_RUNTIME(correlationId)
     globalPid                   INTEGER,                               -- Serialized GlobalId.
     value                       INTEGER   NOT NULL,                    -- Value assigned to memory.
     bytes                       INTEGER   NOT NULL,                    -- Number of bytes set (B).
     graphNodeId                 INTEGER,                               -- REFERENCES CUDA_GRAPH_NODE_EVENTS(graphNodeId)
     memKind                     INTEGER                                -- REFERENCES ENUM_CUDA_MEM_KIND(id)
 );
 CREATE TABLE CUPTI_ACTIVITY_KIND_KERNEL (
     start                       INTEGER   NOT NULL,                    -- Event start timestamp (ns).
     end                         INTEGER   NOT NULL,                    -- Event end timestamp (ns).
     deviceId                    INTEGER   NOT NULL,                    -- Device ID.
     contextId                   INTEGER   NOT NULL,                    -- Context ID.
     streamId                    INTEGER   NOT NULL,                    -- Stream ID.
     correlationId               INTEGER,                               -- REFERENCES CUPTI_ACTIVITY_KIND_RUNTIME(correlationId)
     globalPid                   INTEGER,                               -- Serialized GlobalId.
     demangledName               INTEGER   NOT NULL,                    -- REFERENCES StringIds(id) -- Kernel function name w/ templates
     shortName                   INTEGER   NOT NULL,                    -- REFERENCES StringIds(id) -- Base kernel function name
     mangledName                 INTEGER,                               -- REFERENCES StringIds(id) -- Raw C++ mangled kernel function name
     launchType                  INTEGER,                               -- REFERENCES ENUM_CUDA_KERNEL_LAUNCH_TYPE(id)
     cacheConfig                 INTEGER,                               -- REFERENCES ENUM_CUDA_FUNC_CACHE_CONFIG(id)
     registersPerThread          INTEGER   NOT NULL,                    -- Number of registers required for each thread executing the kernel.
     gridX                       INTEGER   NOT NULL,                    -- X-dimension grid size.
     gridY                       INTEGER   NOT NULL,                    -- Y-dimension grid size.
     gridZ                       INTEGER   NOT NULL,                    -- Z-dimension grid size.
     blockX                      INTEGER   NOT NULL,                    -- X-dimension block size.
     blockY                      INTEGER   NOT NULL,                    -- Y-dimension block size.
     blockZ                      INTEGER   NOT NULL,                    -- Z-dimension block size.
     staticSharedMemory          INTEGER   NOT NULL,                    -- Static shared memory allocated for the kernel (B).
     dynamicSharedMemory         INTEGER   NOT NULL,                    -- Dynamic shared memory reserved for the kernel (B).
     localMemoryPerThread        INTEGER   NOT NULL,                    -- Amount of local memory reserved for each thread (B).
     localMemoryTotal            INTEGER   NOT NULL,                    -- Total amount of local memory reserved for the kernel (B).
     gridId                      INTEGER   NOT NULL,                    -- Unique grid ID of the kernel assigned at runtime.
     sharedMemoryExecuted        INTEGER,                               -- Shared memory size set by the driver.
     graphNodeId                 INTEGER,                               -- REFERENCES CUDA_GRAPH_NODE_EVENTS(graphNodeId)
     sharedMemoryLimitConfig     INTEGER                                -- REFERENCES ENUM_CUDA_SHARED_MEM_LIMIT_CONFIG(id)
 );
 CREATE TABLE CUPTI_ACTIVITY_KIND_SYNCHRONIZATION (
     start                       INTEGER   NOT NULL,                    -- Event start timestamp (ns).
     end                         INTEGER   NOT NULL,                    -- Event end timestamp (ns).
     deviceId                    INTEGER   NOT NULL,                    -- Device ID.
     contextId                   INTEGER   NOT NULL,                    -- Context ID.
     streamId                    INTEGER   NOT NULL,                    -- Stream ID.
     correlationId               INTEGER,                               -- Correlation ID of the synchronization API to which this result is associated.
     globalPid                   INTEGER,                               -- Serialized GlobalId.
     syncType                    INTEGER   NOT NULL,                    -- REFERENCES ENUM_CUPTI_SYNC_TYPE(id)
     eventId                     INTEGER   NOT NULL                     -- Event ID for which the synchronization API is called.
 );
 CREATE TABLE CUPTI_ACTIVITY_KIND_CUDA_EVENT (
     deviceId                    INTEGER   NOT NULL,                    -- Device ID.
     contextId                   INTEGER   NOT NULL,                    -- Context ID.
     streamId                    INTEGER   NOT NULL,                    -- Stream ID.
     correlationId               INTEGER,                               -- Correlation ID of the event record API to which this result is associated.
     globalPid                   INTEGER,                               -- Serialized GlobalId.
     eventId                     INTEGER   NOT NULL                     -- Event ID for which the event record API is called.
 );
 CREATE TABLE CUPTI_ACTIVITY_KIND_GRAPH_TRACE (
     start                       INTEGER   NOT NULL,                    -- Event start timestamp (ns).
     end                         INTEGER   NOT NULL,                    -- Event end timestamp (ns).
     deviceId                    INTEGER   NOT NULL,                    -- Device ID.
     contextId                   INTEGER   NOT NULL,                    -- Context ID.
     greenContextId              INTEGER,                               -- Green context ID.
     streamId                    INTEGER   NOT NULL,                    -- Stream ID.
     correlationId               INTEGER,                               -- REFERENCES CUPTI_ACTIVITY_KIND_RUNTIME(correlationId)
     globalPid                   INTEGER,                               -- Serialized GlobalId.
     graphId                     INTEGER   NOT NULL,                    -- REFERENCES CUDA_GRAPH_EVENTS(graphId)
     graphExecId                 INTEGER   NOT NULL                     -- REFERENCES CUDA_GRAPH_EVENTS(graphExecId)
 );
 CREATE TABLE CUPTI_ACTIVITY_KIND_RUNTIME (
     start                       INTEGER   NOT NULL,                    -- Event start timestamp (ns).
     end                         INTEGER   NOT NULL,                    -- Event end timestamp (ns).
     eventClass                  INTEGER   NOT NULL,                    -- REFERENCES ENUM_NSYS_EVENT_CLASS(id)
     globalTid                   INTEGER,                               -- Serialized GlobalId.
     correlationId               INTEGER,                               -- ID used to identify events that this function call has triggered.
     nameId                      INTEGER   NOT NULL,                    -- REFERENCES StringIds(id) -- Function name
     returnValue                 INTEGER   NOT NULL,                    -- Return value of the function call.
     callchainId                 INTEGER                                -- REFERENCES CUDA_CALLCHAINS(id)
 );
 CREATE TABLE CUDNN_EVENTS (
     start                       INTEGER   NOT NULL,                    -- Event start timestamp (ns).
     end                         INTEGER   NOT NULL,                    -- Event end timestamp (ns).
     eventClass                  INTEGER   NOT NULL,                    -- REFERENCES ENUM_NSYS_EVENT_CLASS(id)
     globalTid                   INTEGER,                               -- Serialized GlobalId.
     nameId                      INTEGER   NOT NULL                     -- REFERENCES StringIds(id) -- Function name
 );
 CREATE TABLE CUBLAS_EVENTS (
     start                       INTEGER   NOT NULL,                    -- Event start timestamp (ns).
     end                         INTEGER   NOT NULL,                    -- Event end timestamp (ns).
     eventClass                  INTEGER   NOT NULL,                    -- REFERENCES ENUM_NSYS_EVENT_CLASS(id)
     globalTid                   INTEGER,                               -- Serialized GlobalId.
     nameId                      INTEGER   NOT NULL                     -- REFERENCES StringIds(id) -- Function name
 );
 CREATE TABLE CUDA_GRAPH_NODE_EVENTS (
     start                       INTEGER   NOT NULL,                    -- Event start timestamp (ns).
     end                         INTEGER   NOT NULL,                    -- Event end timestamp (ns).
     eventClass                  INTEGER   NOT NULL,                    -- REFERENCES ENUM_NSYS_EVENT_CLASS(id)
     globalTid                   INTEGER,                               -- Serialized GlobalId.
     nameId                      INTEGER   NOT NULL,                    -- REFERENCES StringIds(id) -- Function name
     graphNodeId                 INTEGER   NOT NULL,                    -- REFERENCES CUDA_GRAPH_NODE_EVENTS(graphNodeId)
     originalGraphNodeId         INTEGER                                -- Reference to the original graph node ID, if cloned node.
 );
 CREATE TABLE CUDA_GRAPH_EVENTS (
     start                       INTEGER   NOT NULL,                    -- Event start timestamp (ns).
     end                         INTEGER   NOT NULL,                    -- Event end timestamp (ns).
     eventClass                  INTEGER   NOT NULL,                    -- REFERENCES ENUM_NSYS_EVENT_CLASS(id)
     globalTid                   INTEGER,                               -- Serialized GlobalId.
     nameId                      INTEGER   NOT NULL,                    -- REFERENCES StringIds(id) -- Function name
     graphId                     INTEGER,                               -- Graph ID.
     originalGraphId             INTEGER,                               -- Reference to the original graph ID, if cloned.
     graphExecId                 INTEGER                                -- Executable graph ID.
 );
 CREATE TABLE CUDA_UM_CPU_PAGE_FAULT_EVENTS (
     start                       INTEGER   NOT NULL,                    -- Event start timestamp (ns).
     globalPid                   INTEGER   NOT NULL,                    -- Serialized GlobalId.
     address                     INTEGER   NOT NULL,                    -- Virtual address of the page that faulted.
     originalFaultPc             INTEGER,                               -- Program counter of the CPU instruction that caused the page fault.
     CpuInstruction              INTEGER   NOT NULL,                    -- REFERENCES StringIds(id) -- Function name
     module                      INTEGER   NOT NULL,                    -- REFERENCES StringIds(id) -- Module name
     unresolvedFaultPc           INTEGER                                -- True if the program counter was not resolved.
 );
 CREATE TABLE CUDA_UM_GPU_PAGE_FAULT_EVENTS (
     start                       INTEGER   NOT NULL,                    -- Event start timestamp (ns).
     end                         INTEGER   NOT NULL,                    -- Event end timestamp (ns).
     globalPid                   INTEGER   NOT NULL,                    -- Serialized GlobalId.
     deviceId                    INTEGER   NOT NULL,                    -- Device ID.
     address                     INTEGER   NOT NULL,                    -- Virtual address of the page that faulted.
     numberOfPageFaults          INTEGER   NOT NULL,                    -- Number of page faults for the same page.
     faultAccessType             INTEGER   NOT NULL                     -- REFERENCES ENUM_CUDA_UNIF_MEM_ACCESS_TYPE(id)
 );
 CREATE TABLE CUDA_GPU_MEMORY_USAGE_EVENTS (
     start                       INTEGER   NOT NULL,                    -- Event start timestamp (ns).
     globalPid                   INTEGER   NOT NULL,                    -- Serialized GlobalId.
     deviceId                    INTEGER   NOT NULL,                    -- Device ID.
     contextId                   INTEGER   NOT NULL,                    -- Context ID.
     address                     INTEGER   NOT NULL,                    -- Virtual address of the allocation/deallocation.
     pc                          INTEGER   NOT NULL,                    -- Program counter of the allocation/deallocation.
     bytes                       INTEGER   NOT NULL,                    -- Number of bytes allocated/deallocated (B).
     memKind                     INTEGER   NOT NULL,                    -- REFERENCES ENUM_CUDA_MEM_KIND(id)
     memoryOperationType         INTEGER   NOT NULL,                    -- REFERENCES ENUM_CUDA_DEV_MEM_EVENT_OPER(id)
     name                        TEXT,                                  -- Variable name, if available.
     correlationId               INTEGER,                               -- REFERENCES CUPTI_ACTIVITY_KIND_RUNTIME(correlationId)
     localMemoryPoolAddress      INTEGER,                               -- Base address of the local memory pool used
     localMemoryPoolReleaseThreshold   INTEGER,                         -- Release threshold of the local memory pool used
     localMemoryPoolSize         INTEGER,                               -- Size of the local memory pool used
     localMemoryPoolUtilizedSize   INTEGER,                             -- Utilized size of the local memory pool used
     importedMemoryPoolAddress   INTEGER,                               -- Base address of the imported memory pool used
     importedMemoryPoolProcessId   INTEGER                              -- Process ID of the imported memory pool used
 );
 CREATE TABLE CUDA_GPU_MEMORY_POOL_EVENTS (
     start                       INTEGER   NOT NULL,                    -- Event start timestamp (ns).
     globalPid                   INTEGER   NOT NULL,                    -- Serialized GlobalId.
     deviceId                    INTEGER   NOT NULL,                    -- Device ID.
     address                     INTEGER   NOT NULL,                    -- The base virtual address of the memory pool.
     operationType               INTEGER   NOT NULL,                    -- REFERENCES ENUM_CUDA_MEMPOOL_OPER(id)
     poolType                    INTEGER   NOT NULL,                    -- REFERENCES ENUM_CUDA_MEMPOOL_TYPE(id)
     correlationId               INTEGER,                               -- REFERENCES CUPTI_ACTIVITY_KIND_RUNTIME(correlationId)
     minBytesToKeep              INTEGER,                               -- Minimum number of bytes to keep of the memory pool.
     localMemoryPoolReleaseThreshold   INTEGER,                         -- Release threshold of the local memory pool used
     localMemoryPoolSize         INTEGER,                               -- Size of the local memory pool used
     localMemoryPoolUtilizedSize   INTEGER                              -- Utilized size of the local memory pool used
 );
 CREATE TABLE CUDA_CALLCHAINS (
     id                          INTEGER   NOT NULL,                    -- Part of PRIMARY KEY (id, stackDepth).
     symbol                      INTEGER   NOT NULL,                    -- REFERENCES StringIds(id) -- Function name
     module                      INTEGER   NOT NULL,                    -- REFERENCES StringIds(id) -- Module name
     unresolved                  INTEGER,                               -- True if the symbol was not resolved.
     originalIP                  INTEGER,                               -- Instruction pointer value.
     stackDepth                  INTEGER   NOT NULL,                    -- Zero-base index of the given function in call stack.

     PRIMARY KEY (id, stackDepth)
 );
 CREATE TABLE MPI_RANKS (
     -- Mapping of global thread IDs (gtid) to MPI ranks

     globalTid                   INTEGER   NOT NULL,                    -- Serialized GlobalId.
     rank                        INTEGER   NOT NULL                     -- MPI rank
 );
 CREATE TABLE MPI_P2P_EVENTS (
     start                       INTEGER   NOT NULL,                    -- Event start timestamp (ns).
     end                         INTEGER,                               -- Event end timestamp (ns).
     globalTid                   INTEGER,                               -- Serialized GlobalId.
     textId                      INTEGER,                               -- REFERENCES StringIds(id) -- Registered NVTX domain
     commHandle                  INTEGER,                               -- MPI communicator handle
     tag                         INTEGER,                               -- MPI message tag
     remoteRank                  INTEGER,                               -- MPI remote rank (destination or source)
     size                        INTEGER,                               -- MPI message size in bytes
     requestHandle               INTEGER                                -- MPI request handle
 );
 CREATE TABLE MPI_COLLECTIVES_EVENTS (
     start                       INTEGER   NOT NULL,                    -- Event start timestamp (ns).
     end                         INTEGER,                               -- Event end timestamp (ns).
     globalTid                   INTEGER,                               -- Serialized GlobalId.
     textId                      INTEGER,                               -- REFERENCES StringIds(id) -- Registered NVTX domain
     commHandle                  INTEGER,                               -- MPI communicator handle
     rootRank                    INTEGER,                               -- root rank in the collective
     size                        INTEGER,                               -- MPI message size in bytes (send size for bidirectional ops)
     recvSize                    INTEGER,                               -- MPI receive size in bytes
     requestHandle               INTEGER                                -- MPI request handle
 );
 CREATE TABLE MPI_START_WAIT_EVENTS (
     -- MPI_Wait* and MPI_Start*

     start                       INTEGER   NOT NULL,                    -- Event start timestamp (ns).
     end                         INTEGER,                               -- Event end timestamp (ns).
     globalTid                   INTEGER,                               -- Serialized GlobalId.
     textId                      INTEGER,                               -- REFERENCES StringIds(id) -- Registered NVTX domain
     requestHandle               INTEGER                                -- MPI request handle
 );
 CREATE TABLE MPI_OTHER_EVENTS (
     -- MPI events without additional parameters

     start                       INTEGER   NOT NULL,                    -- Event start timestamp (ns).
     end                         INTEGER,                               -- Event end timestamp (ns).
     globalTid                   INTEGER,                               -- Serialized GlobalId.
     textId                      INTEGER                                -- REFERENCES StringIds(id) -- Registered NVTX domain
 );
 CREATE TABLE UCP_WORKERS (
     globalTid                   INTEGER   NOT NULL,                    -- Serialized GlobalId.
     workerUid                   INTEGER   NOT NULL                     -- UCP worker UID
 );
 CREATE TABLE UCP_SUBMIT_EVENTS (
     start                       INTEGER   NOT NULL,                    -- Event start timestamp (ns).
     end                         INTEGER,                               -- Event end timestamp (ns).
     globalTid                   INTEGER,                               -- Serialized GlobalId.
     textId                      INTEGER,                               -- REFERENCES StringIds(id) -- Registered NVTX domain
     bufferAddr                  INTEGER,                               -- Address of the message buffer
     packedSize                  INTEGER,                               -- Message size (packed) in bytes
     peerWorkerUid               INTEGER,                               -- Peer's UCP worker UID
     tag                         INTEGER                                -- UCP message tag
 );
 CREATE TABLE UCP_PROGRESS_EVENTS (
     start                       INTEGER   NOT NULL,                    -- Event start timestamp (ns).
     end                         INTEGER,                               -- Event end timestamp (ns).
     globalTid                   INTEGER,                               -- Serialized GlobalId.
     textId                      INTEGER,                               -- REFERENCES StringIds(id) -- Registered NVTX domain
     bufferAddr                  INTEGER,                               -- Address of the message buffer
     packedSize                  INTEGER,                               -- Message size (packed) in bytes
     peerWorkerUid               INTEGER,                               -- Peer's UCP worker UID
     tag                         INTEGER                                -- UCP message tag
 );
 CREATE TABLE UCP_EVENTS (
     -- UCP events without additional parameters

     start                       INTEGER   NOT NULL,                    -- Event start timestamp (ns).
     end                         INTEGER,                               -- Event end timestamp (ns).
     globalTid                   INTEGER,                               -- Serialized GlobalId.
     textId                      INTEGER                                -- REFERENCES StringIds(id) -- Registered NVTX domain
 );
 CREATE TABLE NVTX_EVENTS (
     start                       INTEGER   NOT NULL,                    -- Event start timestamp (ns).
     end                         INTEGER,                               -- Event end timestamp (ns).
     eventType                   INTEGER   NOT NULL,                    -- REFERENCES ENUM_NSYS_EVENT_TYPE(id)
     rangeId                     INTEGER,                               -- Correlation ID returned from a nvtxRangeStart call.
     category                    INTEGER,                               -- User-controlled ID that can be used to group events.
     color                       INTEGER,                               -- Encoded ARGB color value.
     text                        TEXT,                                  -- Optional text message for non registered strings.
     globalTid                   INTEGER,                               -- Serialized GlobalId.
     endGlobalTid                INTEGER,                               -- Serialized GlobalId.
     textId                      INTEGER,                               -- REFERENCES StringIds(id) -- Registered NVTX domain
     domainId                    INTEGER,                               -- User-controlled ID that can be used to group events.
     uint64Value                 INTEGER,                               -- One of possible payload value union members.
     int64Value                  INTEGER,                               -- One of possible payload value union members.
     doubleValue                 REAL,                                  -- One of possible payload value union members.
     uint32Value                 INTEGER,                               -- One of possible payload value union members.
     int32Value                  INTEGER,                               -- One of possible payload value union members.
     floatValue                  REAL,                                  -- One of possible payload value union members.
     jsonTextId                  INTEGER,                               -- One of possible payload value union members.
     jsonText                    TEXT                                   -- One of possible payload value union members.
 );
 CREATE TABLE OPENGL_API (
     start                       INTEGER   NOT NULL,                    -- Event start timestamp (ns).
     end                         INTEGER   NOT NULL,                    -- Event end timestamp (ns).
     eventClass                  INTEGER   NOT NULL,                    -- REFERENCES ENUM_NSYS_EVENT_TYPE(id)
     globalTid                   INTEGER,                               -- Serialized GlobalId.
     endGlobalTid                INTEGER,                               -- Serialized GlobalId.
     correlationId               INTEGER,                               -- First ID matching an API call to GPU workloads.
     endCorrelationId            INTEGER,                               -- Last ID matching an API call to GPU workloads.
     nameId                      INTEGER   NOT NULL,                    -- REFERENCES StringIds(id) -- First function name
     endNameId                   INTEGER,                               -- REFERENCES StringIds(id) -- Last function name
     returnValue                 INTEGER   NOT NULL,                    -- Return value of the function call.
     frameId                     INTEGER,                               -- Index of the graphics frame starting from 1.
     contextId                   INTEGER,                               -- Context ID.
     gpu                         INTEGER,                               -- GPU index.
     display                     INTEGER                                -- Display ID.
 );
 CREATE TABLE OPENGL_WORKLOAD (
     start                       INTEGER   NOT NULL,                    -- Event start timestamp (ns).
     end                         INTEGER   NOT NULL,                    -- Event end timestamp (ns).
     eventClass                  INTEGER   NOT NULL,                    -- REFERENCES ENUM_NSYS_EVENT_TYPE(id)
     globalTid                   INTEGER,                               -- Serialized GlobalId.
     endGlobalTid                INTEGER,                               -- Serialized GlobalId.
     correlationId               INTEGER,                               -- First ID matching an API call to GPU workloads.
     endCorrelationId            INTEGER,                               -- Last ID matching an API call to GPU workloads.
     nameId                      INTEGER   NOT NULL,                    -- REFERENCES StringIds(id) -- First function name
     endNameId                   INTEGER,                               -- REFERENCES StringIds(id) -- Last function name
     returnValue                 INTEGER   NOT NULL,                    -- Return value of the function call.
     frameId                     INTEGER,                               -- Index of the graphics frame starting from 1.
     contextId                   INTEGER,                               -- Context ID.
     gpu                         INTEGER,                               -- GPU index.
     display                     INTEGER                                -- Display ID.
 );
 CREATE TABLE KHR_DEBUG_EVENTS (
     eventClass                  INTEGER   NOT NULL,                    -- REFERENCES ENUM_NSYS_EVENT_TYPE(id)
     start                       INTEGER   NOT NULL,                    -- Event start timestamp (ns).
     end                         INTEGER,                               -- Event end timestamp (ns).
     textId                      INTEGER,                               -- REFERENCES StringIds(id) -- Debug marker/group text
     globalTid                   INTEGER,                               -- Serialized GlobalId.
     source                      INTEGER,                               -- REFERENCES ENUM_OPENGL_DEBUG_SOURCE(id)
     khrdType                    INTEGER,                               -- REFERENCES ENUM_OPENGL_DEBUG_TYPE(id)
     id                          INTEGER,                               -- KHR event ID.
     severity                    INTEGER,                               -- REFERENCES ENUM_OPENGL_DEBUG_SEVERITY(id)
     correlationId               INTEGER,                               -- ID used to correlate KHR CPU trace to GPU trace.
     context                     INTEGER                                -- Context ID.
 );
 CREATE TABLE OSRT_API (
     -- OS runtime libraries traced to gather information about low-level userspace APIs.

     start                       INTEGER   NOT NULL,                    -- Event start timestamp (ns).
     end                         INTEGER   NOT NULL,                    -- Event end timestamp (ns).
     eventClass                  INTEGER   NOT NULL,                    -- REFERENCES ENUM_NSYS_EVENT_CLASS(id)
     globalTid                   INTEGER,                               -- Serialized GlobalId.
     nameId                      INTEGER   NOT NULL,                    -- REFERENCES StringIds(id) -- Function name
     returnValue                 INTEGER   NOT NULL,                    -- Return value of the function call.
     nestingLevel                INTEGER,                               -- Zero-base index of the nesting level.
     callchainId                 INTEGER   NOT NULL                     -- REFERENCES OSRT_CALLCHAINS(id)
 );
 CREATE TABLE OSRT_CALLCHAINS (
     -- Callchains attached to OSRT events, depending on selected profiling settings.

     id                          INTEGER   NOT NULL,                    -- Part of PRIMARY KEY (id, stackDepth).
     symbol                      INTEGER   NOT NULL,                    -- REFERENCES StringIds(id) -- Function name
     module                      INTEGER   NOT NULL,                    -- REFERENCES StringIds(id) -- Module name
     kernelMode                  INTEGER,                               -- True if kernel mode.
     thumbCode                   INTEGER,                               -- True if thumb code.
     unresolved                  INTEGER,                               -- True if the symbol was not resolved.
     specialEntry                INTEGER,                               -- True if artifical entry added during processing callchain.
     originalIP                  INTEGER,                               -- Instruction pointer value.
     unwindMethod                INTEGER,                               -- REFERENCES ENUM_STACK_UNWIND_METHOD(id)
     stackDepth                  INTEGER   NOT NULL,                    -- Zero-base index of the given function in call stack.

     PRIMARY KEY (id, stackDepth)
 );
 CREATE TABLE PROFILER_OVERHEAD (
     start                       INTEGER   NOT NULL,                    -- Event start timestamp (ns).
     end                         INTEGER   NOT NULL,                    -- Event end timestamp (ns).
     globalTid                   INTEGER,                               -- Serialized GlobalId.
     nameId                      INTEGER   NOT NULL,                    -- REFERENCES StringIds(id) -- Function name
     returnValue                 INTEGER   NOT NULL                     -- Return value of the function call.
 );
 CREATE TABLE SCHED_EVENTS (
     -- Thread scheduling events.

     start                       INTEGER   NOT NULL,                    -- Event start timestamp (ns).
     cpu                         INTEGER   NOT NULL,                    -- ID of CPU this thread was scheduled in or out.
     isSchedIn                   INTEGER   NOT NULL,                    -- 0 if thread was scheduled out, non-zero otherwise.
     globalTid                   INTEGER                                -- Serialized GlobalId.
 );
 CREATE TABLE COMPOSITE_EVENTS (
     -- Thread sampling events.

     id                          INTEGER   NOT NULL   PRIMARY KEY,      -- ID of the composite event.
     start                       INTEGER   NOT NULL,                    -- Event start timestamp (ns).
     cpu                         INTEGER,                               -- ID of CPU this thread was running on.
     threadState                 INTEGER,                               -- REFERENCES ENUM_SAMPLING_THREAD_STATE(id)
     globalTid                   INTEGER,                               -- Serialized GlobalId.
     cpuCycles                   INTEGER   NOT NULL                     -- Value of Performance Monitoring Unit (PMU) counter.
 );
 CREATE TABLE SAMPLING_CALLCHAINS (
     -- Callchain entries obtained from composite events, used to construct function table views.

     id                          INTEGER   NOT NULL,                    -- REFERENCES COMPOSITE_EVENTS(id)
     symbol                      INTEGER   NOT NULL,                    -- REFERENCES StringIds(id) -- Function name
     module                      INTEGER   NOT NULL,                    -- REFERENCES StringIds(id) -- Module name
     kernelMode                  INTEGER,                               -- True if kernel mode.
     thumbCode                   INTEGER,                               -- True if thumb code.
     unresolved                  INTEGER,                               -- True if the symbol was not resolved.
     specialEntry                INTEGER,                               -- True if artifical entry added during processing callchain.
     originalIP                  INTEGER,                               -- Instruction pointer value.
     unwindMethod                INTEGER,                               -- REFERENCES ENUM_STACK_UNWIND_METHOD(id)
     stackDepth                  INTEGER   NOT NULL,                    -- Zero-base index of the given function in call stack.

     PRIMARY KEY (id, stackDepth)
 );
 CREATE TABLE PERF_EVENT_CPU_RAW_EVENT (
     -- Sampled CPU Performance Counters.

     start                       INTEGER   NOT NULL,                    -- Event start timestamp (ns).
     end                         INTEGER   NOT NULL,                    -- Event end timestamp (ns).
     vmId                        INTEGER,                               -- VM ID.
     componentId                 INTEGER,                               -- Perf Event Component ID (usually CPU Core ID)
     eventId                     INTEGER,                               -- REFERENCES TARGET_INFO_PERF_METRIC(id)
     count                       INTEGER                                -- Counter data value
 );
 CREATE TABLE PERF_EVENT_CPU_METRIC_EVENT (
     -- CPU Metric values from Sampled Performance Counters.

     start                       INTEGER   NOT NULL,                    -- Event start timestamp (ns).
     end                         INTEGER   NOT NULL,                    -- Event end timestamp (ns).
     vmId                        INTEGER,                               -- VM ID.
     componentId                 INTEGER,                               -- Perf Event Component ID (usually CPU Core ID)
     metricId                    INTEGER,                               -- REFERENCES TARGET_INFO_PERF_METRIC(id)
     value                       REAL                                   -- Metric data value
 );
 CREATE TABLE SLI_QUERIES (
     start                       INTEGER   NOT NULL,                    -- Event start timestamp (ns).
     end                         INTEGER   NOT NULL,                    -- Event end timestamp (ns).
     eventClass                  INTEGER   NOT NULL,                    -- REFERENCES ENUM_NSYS_EVENT_CLASS(id)
     globalTid                   INTEGER,                               -- Serialized GlobalId.
     gpu                         INTEGER   NOT NULL,                    -- GPU index.
     frameId                     INTEGER   NOT NULL,                    -- Index of the graphics frame starting from 1.
     occQueryIssued              INTEGER   NOT NULL,                    -- Occlusion query issued.
     occQueryAsked               INTEGER   NOT NULL,                    -- Occlusion query asked.
     eventQueryIssued            INTEGER   NOT NULL,                    -- Event query issued.
     eventQueryAsked             INTEGER   NOT NULL,                    -- Event query asked.
     numberOfTransferEvents      INTEGER   NOT NULL,                    -- Number of transfer events.
     amountOfTransferredData     INTEGER   NOT NULL                     -- Cumulative size of resource data that was transferred.
 );
 CREATE TABLE SLI_P2P (
     start                       INTEGER   NOT NULL,                    -- Event start timestamp (ns).
     end                         INTEGER   NOT NULL,                    -- Event end timestamp (ns).
     eventClass                  INTEGER   NOT NULL,                    -- REFERENCES ENUM_NSYS_EVENT_CLASS(id)
     globalTid                   INTEGER,                               -- Serialized GlobalId.
     gpu                         INTEGER   NOT NULL,                    -- GPU index.
     frameId                     INTEGER   NOT NULL,                    -- Index of the graphics frame starting from 1.
     transferSkipped             INTEGER   NOT NULL,                    -- Number of transfers that were skipped.
     srcGpu                      INTEGER   NOT NULL,                    -- Source GPU ID.
     dstGpu                      INTEGER   NOT NULL,                    -- Destination GPU ID.
     numSubResources             INTEGER   NOT NULL,                    -- Number of sub-resources to transfer.
     resourceSize                INTEGER   NOT NULL,                    -- Size of resource.
     subResourceIdx              INTEGER   NOT NULL,                    -- Sub-resource index.
     smplWidth                   INTEGER,                               -- Sub-resource surface width in samples.
     smplHeight                  INTEGER,                               -- Sub-resource surface height in samples.
     smplDepth                   INTEGER,                               -- Sub-resource surface depth in samples.
     bytesPerElement             INTEGER,                               -- Number of bytes per element.
     dxgiFormat                  INTEGER,                               -- REFERENCES ENUM_DXGI_FORMAT(id)
     logSurfaceNames             TEXT,                                  -- Surface name.
     transferInfo                INTEGER,                               -- REFERENCES ENUM_SLI_TRANSER(id)
     isEarlyPushManagedByNvApi   INTEGER,                               -- True if early push managed by NVAPI. False otherwise.
     useAsyncP2pForResolve       INTEGER,                               -- True if async Peer-to-Peer used for resolve. False otherwise.
     transferFuncName            TEXT,                                  -- "A - BE" for asynchronous transfer, "S - BE" for synchronous transfer.
     regimeName                  TEXT,                                  -- Name of the regime scope that includes the resource.
     debugName                   TEXT,                                  -- Debug name assigned to the resource by the application code.
     bindType                    TEXT                                   -- Bind type.
 );
 CREATE TABLE SLI_STATS (
     start                       INTEGER   NOT NULL,                    -- Event start timestamp (ns).
     end                         INTEGER   NOT NULL,                    -- Event end timestamp (ns).
     eventClass                  INTEGER   NOT NULL,                    -- REFERENCES ENUM_NSYS_EVENT_CLASS(id)
     globalTid                   INTEGER,                               -- Serialized GlobalId.
     gpu                         INTEGER   NOT NULL,                    -- GPU index.
     countComplexFrames          INTEGER   NOT NULL,                    -- Complex frames count.
     countStats                  INTEGER   NOT NULL,                    -- Number of frame statistics collected for the inactive-time histogram.
     totalInactiveTime           INTEGER   NOT NULL,                    -- Total inactive time (µs).
     minPbSize                   INTEGER   NOT NULL,                    -- Min push buffer size.
     maxPbSize                   INTEGER   NOT NULL,                    -- Max push buffer size.
     totalPbSize                 INTEGER   NOT NULL                     -- Total push buffer size.
 );
 CREATE TABLE DX12_API (
     id                          INTEGER   NOT NULL   PRIMARY KEY,
     start                       INTEGER   NOT NULL,                    -- Event start timestamp (ns).
     end                         INTEGER   NOT NULL,                    -- Event end timestamp (ns).
     eventClass                  INTEGER   NOT NULL,                    -- REFERENCES ENUM_NSYS_EVENT_CLASS(id)
     globalTid                   INTEGER,                               -- Serialized GlobalId.
     correlationId               INTEGER,                               -- First ID matching an API call to GPU workloads.
     endCorrelationId            INTEGER,                               -- Last ID matching an API call to GPU workloads.
     nameId                      INTEGER   NOT NULL,                    -- REFERENCES StringIds(id) -- Function name
     shortContextId              INTEGER,                               -- Short form of the COM interface object address.
     frameId                     INTEGER,                               -- Index of the graphics frame starting from 1.
     color                       INTEGER,                               -- Encoded ARGB color value.
     textId                      INTEGER,                               -- REFERENCES StringIds(id) -- PIX marker text
     commandListType             INTEGER,                               -- REFERENCES ENUM_D3D12_CMD_LIST_TYPE(id)
     objectNameId                INTEGER,                               -- REFERENCES StringIds(id) -- D3D12 object name
     longContextId               INTEGER                                -- Long form of the COM interface object address.
 );
 CREATE TABLE DX12_WORKLOAD (
     start                       INTEGER   NOT NULL,                    -- Event start timestamp (ns).
     end                         INTEGER   NOT NULL,                    -- Event end timestamp (ns).
     eventClass                  INTEGER   NOT NULL,                    -- REFERENCES ENUM_NSYS_EVENT_CLASS(id)
     globalTid                   INTEGER,                               -- Serialized GlobalId.
     correlationId               INTEGER,                               -- First ID matching an API call to GPU workloads.
     endCorrelationId            INTEGER,                               -- Last ID matching an API call to GPU workloads.
     nameId                      INTEGER   NOT NULL,                    -- REFERENCES StringIds(id) -- Function name
     shortContextId              INTEGER,                               -- Short form of the COM interface object address.
     frameId                     INTEGER,                               -- Index of the graphics frame starting from 1.
     gpu                         INTEGER,                               -- GPU index.
     color                       INTEGER,                               -- Encoded ARGB color value.
     textId                      INTEGER,                               -- REFERENCES StringIds(id) -- PIX marker text
     commandListType             INTEGER,                               -- REFERENCES ENUM_D3D12_CMD_LIST_TYPE(id)
     objectNameId                INTEGER,                               -- REFERENCES StringIds(id) -- D3D12 object name
     longContextId               INTEGER                                -- Long form of the COM interface object address.
 );
 CREATE TABLE DX12_MEMORY_OPERATION (
     gpu                         INTEGER,                               -- GPU index.
     rangeStart                  INTEGER,                               -- Offset denoting the beginning of a memory range (B).
     rangeEnd                    INTEGER,                               -- Offset denoting the end of a memory range (B).
     subresourceId               INTEGER,                               -- Subresource index.
     heapType                    INTEGER,                               -- REFERENCES ENUM_D3D12_HEAP_TYPE(id)
     heapFlags                   INTEGER,                               -- REFERENCES ENUM_D3D12_HEAP_FLAGS(id)
     cpuPageProperty             INTEGER,                               -- REFERENCES ENUM_D3D12_PAGE_PROPERTY(id)
     nvApiFlags                  INTEGER,                               -- NV specific flags. See docs for specifics.
     traceEventId                INTEGER   NOT NULL                     -- REFERENCES DX12_API(id)
 );
 CREATE TABLE VULKAN_API (
     id                          INTEGER   NOT NULL   PRIMARY KEY,
     start                       INTEGER   NOT NULL,                    -- Event start timestamp (ns).
     end                         INTEGER   NOT NULL,                    -- Event end timestamp (ns).
     eventClass                  INTEGER   NOT NULL,                    -- REFERENCES ENUM_NSYS_EVENT_CLASS(id)
     globalTid                   INTEGER,                               -- Serialized GlobalId.
     correlationId               INTEGER,                               -- First ID matching an API call to GPU workloads.
     endCorrelationId            INTEGER,                               -- Last ID matching an API call to GPU workloads.
     nameId                      INTEGER   NOT NULL,                    -- REFERENCES StringIds(id) -- Function name
     contextId                   INTEGER                                -- Short form of the interface object address.
 );
 CREATE TABLE VULKAN_WORKLOAD (
     start                       INTEGER   NOT NULL,                    -- Event start timestamp (ns).
     end                         INTEGER   NOT NULL,                    -- Event end timestamp (ns).
     eventClass                  INTEGER   NOT NULL,                    -- REFERENCES ENUM_NSYS_EVENT_CLASS(id)
     globalTid                   INTEGER,                               -- Serialized GlobalId.
     correlationId               INTEGER,                               -- First ID matching an API call to GPU workloads.
     endCorrelationId            INTEGER,                               -- Last ID matching an API call to GPU workloads.
     nameId                      INTEGER   NOT NULL,                    -- REFERENCES StringIds(id) -- Function name
     gpu                         INTEGER,                               -- GPU index.
     contextId                   INTEGER,                               -- Short form of the interface object address.
     color                       INTEGER,                               -- Encoded ARGB color value.
     textId                      INTEGER                                -- REFERENCES StringIds(id) -- Vulkan CPU debug marker string
 );
 CREATE TABLE VULKAN_DEBUG_API (
     start                       INTEGER   NOT NULL,                    -- Event start timestamp (ns).
     end                         INTEGER   NOT NULL,                    -- Event end timestamp (ns).
     eventClass                  INTEGER   NOT NULL,                    -- REFERENCES ENUM_NSYS_EVENT_CLASS(id)
     globalTid                   INTEGER,                               -- Serialized GlobalId.
     correlationId               INTEGER,                               -- First ID matching an API call to GPU workloads.
     endCorrelationId            INTEGER,                               -- Last ID matching an API call to GPU workloads.
     nameId                      INTEGER   NOT NULL,                    -- REFERENCES StringIds(id) -- Function name
     contextId                   INTEGER,                               -- Short form of the interface object address.
     color                       INTEGER,                               -- Encoded ARGB color value.
     textId                      INTEGER                                -- REFERENCES StringIds(id) -- Vulkan CPU debug marker string
 );
 CREATE TABLE VULKAN_PIPELINE_CREATION_EVENTS (
     id                          INTEGER   NOT NULL   PRIMARY KEY,      -- ID of the pipeline creation event.
     duration                    INTEGER,                               -- Event duration (ns).
     flags                       INTEGER,                               -- REFERENCES ENUM_VULKAN_PIPELINE_CREATION_FLAGS(id)
     traceEventId                INTEGER   NOT NULL                     -- REFERENCES VULKAN_API(id) -- ID of the attached vulkan API.
 );
 CREATE TABLE VULKAN_PIPELINE_STAGE_EVENTS (
     id                          INTEGER   NOT NULL   PRIMARY KEY,      -- ID of the pipeline stage event.
     duration                    INTEGER,                               -- Event duration (ns).
     flags                       INTEGER,                               -- REFERENCES ENUM_VULKAN_PIPELINE_CREATION_FLAGS(id)
     creationEventId             INTEGER   NOT NULL                     -- REFERENCES VULKAN_PIPELINE_CREATION_EVENTS(id) -- ID of the attached pipeline creation event.
 );
 CREATE TABLE GPU_CONTEXT_SWITCH_EVENTS (
     tag                         INTEGER   NOT NULL,                    -- REFERENCES ENUM_GPU_CTX_SWITCH(id)
     vmId                        INTEGER   NOT NULL,                    -- VM ID.
     seqNo                       INTEGER   NOT NULL,                    -- Sequential event number.
     contextId                   INTEGER   NOT NULL,                    -- Context ID.
     timestamp                   INTEGER   NOT NULL,                    -- Event start timestamp (ns).
     globalPid                   INTEGER,                               -- Serialized GlobalId.
     gpuId                       INTEGER                                -- GPU index.
 );
 CREATE TABLE ETW_EVENTS_DEPRECATED_TABLE (
     start                       INTEGER   NOT NULL,                    -- Event start timestamp (ns).
     end                         INTEGER   NOT NULL,                    -- Event end timestamp (ns).
     globalTid                   INTEGER,                               -- Serialized GlobalId.
     providerName                INTEGER,                               -- REFERENCES StringIds(id) -- Tracing events provider name
     taskName                    INTEGER,                               -- REFERENCES StringIds(id) -- Event task name
     description                 INTEGER                                -- REFERENCES StringIds(id) -- Decoded event value
 );
 CREATE TABLE OPENMP_EVENT_KIND_THREAD (
     start                       INTEGER   NOT NULL,                    -- Event start timestamp (ns).
     end                         INTEGER   NOT NULL,                    -- Event end timestamp (ns).
     eventClass                  INTEGER   NOT NULL,                    -- REFERENCES ENUM_NSYS_EVENT_CLASS(id)
     globalTid                   INTEGER,                               -- Serialized GlobalId.
     correlationId               INTEGER,                               -- Currently unused.
     nameId                      INTEGER   NOT NULL,                    -- REFERENCES StringIds(id) -- Event name
     eventKind                   INTEGER,                               -- REFERENCES ENUM_OPENMP_EVENT_KIND(id)
     threadId                    INTEGER,                               -- Internal thread sequence starting from 1.
     threadType                  INTEGER                                -- REFERENCES ENUM_OPENMP_THREAD(id)
 );
 CREATE TABLE OPENMP_EVENT_KIND_PARALLEL (
     start                       INTEGER   NOT NULL,                    -- Event start timestamp (ns).
     end                         INTEGER   NOT NULL,                    -- Event end timestamp (ns).
     eventClass                  INTEGER   NOT NULL,                    -- REFERENCES ENUM_NSYS_EVENT_CLASS(id)
     globalTid                   INTEGER,                               -- Serialized GlobalId.
     correlationId               INTEGER,                               -- Currently unused.
     nameId                      INTEGER   NOT NULL,                    -- REFERENCES StringIds(id) -- Event name
     eventKind                   INTEGER,                               -- REFERENCES ENUM_OPENMP_EVENT_KIND(id)
     parallelId                  INTEGER,                               -- Internal parallel region sequence starting from 1.
     parentTaskId                INTEGER                                -- ID for task that creates this parallel region.
 );
 CREATE TABLE OPENMP_EVENT_KIND_SYNC_REGION_WAIT (
     start                       INTEGER   NOT NULL,                    -- Event start timestamp (ns).
     end                         INTEGER   NOT NULL,                    -- Event end timestamp (ns).
     eventClass                  INTEGER   NOT NULL,                    -- REFERENCES ENUM_NSYS_EVENT_CLASS(id)
     globalTid                   INTEGER,                               -- Serialized GlobalId.
     correlationId               INTEGER,                               -- Currently unused.
     nameId                      INTEGER   NOT NULL,                    -- REFERENCES StringIds(id) -- Event name
     eventKind                   INTEGER,                               -- REFERENCES ENUM_OPENMP_EVENT_KIND(id)
     parallelId                  INTEGER,                               -- ID of the parallel region that this event belongs to.
     taskId                      INTEGER,                               -- ID of the task that this event belongs to.
     kind                        INTEGER                                -- REFERENCES ENUM_OPENMP_SYNC_REGION(id)
 );
 CREATE TABLE OPENMP_EVENT_KIND_SYNC_REGION (
     start                       INTEGER   NOT NULL,                    -- Event start timestamp (ns).
     end                         INTEGER   NOT NULL,                    -- Event end timestamp (ns).
     eventClass                  INTEGER   NOT NULL,                    -- REFERENCES ENUM_NSYS_EVENT_CLASS(id)
     globalTid                   INTEGER,                               -- Serialized GlobalId.
     correlationId               INTEGER,                               -- Currently unused.
     nameId                      INTEGER   NOT NULL,                    -- REFERENCES StringIds(id) -- Event name
     eventKind                   INTEGER,                               -- REFERENCES ENUM_OPENMP_EVENT_KIND(id)
     parallelId                  INTEGER,                               -- ID of the parallel region that this event belongs to.
     taskId                      INTEGER,                               -- ID of the task that this event belongs to.
     kind                        INTEGER                                -- REFERENCES ENUM_OPENMP_SYNC_REGION(id)
 );
 CREATE TABLE OPENMP_EVENT_KIND_TASK (
     start                       INTEGER   NOT NULL,                    -- Event start timestamp (ns).
     end                         INTEGER   NOT NULL,                    -- Event end timestamp (ns).
     eventClass                  INTEGER   NOT NULL,                    -- REFERENCES ENUM_NSYS_EVENT_CLASS(id)
     globalTid                   INTEGER,                               -- Serialized GlobalId.
     correlationId               INTEGER,                               -- Currently unused.
     nameId                      INTEGER   NOT NULL,                    -- REFERENCES StringIds(id) -- Event name
     eventKind                   INTEGER,                               -- REFERENCES ENUM_OPENMP_EVENT_KIND(id)
     parallelId                  INTEGER,                               -- ID of the parallel region that this event belongs to.
     taskId                      INTEGER,                               -- ID of the task that this event belongs to.
     kind                        INTEGER                                -- REFERENCES ENUM_OPENMP_TASK_FLAG(id)
 );
 CREATE TABLE OPENMP_EVENT_KIND_MASTER (
     start                       INTEGER   NOT NULL,                    -- Event start timestamp (ns).
     end                         INTEGER   NOT NULL,                    -- Event end timestamp (ns).
     eventClass                  INTEGER   NOT NULL,                    -- REFERENCES ENUM_NSYS_EVENT_CLASS(id)
     globalTid                   INTEGER,                               -- Serialized GlobalId.
     correlationId               INTEGER,                               -- Currently unused.
     nameId                      INTEGER   NOT NULL,                    -- REFERENCES StringIds(id) -- Event name
     eventKind                   INTEGER,                               -- REFERENCES ENUM_OPENMP_EVENT_KIND(id)
     parallelId                  INTEGER,                               -- ID of the parallel region that this event belongs to.
     taskId                      INTEGER                                -- ID of the task that this event belongs to.
 );
 CREATE TABLE OPENMP_EVENT_KIND_REDUCTION (
     start                       INTEGER   NOT NULL,                    -- Event start timestamp (ns).
     end                         INTEGER   NOT NULL,                    -- Event end timestamp (ns).
     eventClass                  INTEGER   NOT NULL,                    -- REFERENCES ENUM_NSYS_EVENT_CLASS(id)
     globalTid                   INTEGER,                               -- Serialized GlobalId.
     correlationId               INTEGER,                               -- Currently unused.
     nameId                      INTEGER   NOT NULL,                    -- REFERENCES StringIds(id) -- Event name
     eventKind                   INTEGER,                               -- REFERENCES ENUM_OPENMP_EVENT_KIND(id)
     parallelId                  INTEGER,                               -- ID of the parallel region that this event belongs to.
     taskId                      INTEGER                                -- ID of the task that this event belongs to.
 );
 CREATE TABLE OPENMP_EVENT_KIND_TASK_CREATE (
     start                       INTEGER   NOT NULL,                    -- Event start timestamp (ns).
     end                         INTEGER   NOT NULL,                    -- Event end timestamp (ns).
     eventClass                  INTEGER   NOT NULL,                    -- REFERENCES ENUM_NSYS_EVENT_CLASS(id)
     globalTid                   INTEGER,                               -- Serialized GlobalId.
     correlationId               INTEGER,                               -- Currently unused.
     nameId                      INTEGER   NOT NULL,                    -- REFERENCES StringIds(id) -- Event name
     eventKind                   INTEGER,                               -- REFERENCES ENUM_OPENMP_EVENT_KIND(id)
     parentTaskId                INTEGER,                               -- ID of the parent task that is creating a new task.
     newTaskId                   INTEGER                                -- ID of the new task that is being created.
 );
 CREATE TABLE OPENMP_EVENT_KIND_TASK_SCHEDULE (
     start                       INTEGER   NOT NULL,                    -- Event start timestamp (ns).
     end                         INTEGER   NOT NULL,                    -- Event end timestamp (ns).
     eventClass                  INTEGER   NOT NULL,                    -- REFERENCES ENUM_NSYS_EVENT_CLASS(id)
     globalTid                   INTEGER,                               -- Serialized GlobalId.
     correlationId               INTEGER,                               -- Currently unused.
     nameId                      INTEGER   NOT NULL,                    -- REFERENCES StringIds(id) -- Event name
     eventKind                   INTEGER,                               -- REFERENCES ENUM_OPENMP_EVENT_KIND(id)
     parallelId                  INTEGER,                               -- ID of the parallel region that this event belongs to.
     priorTaskId                 INTEGER,                               -- ID of the task that is being switched out.
     priorTaskStatus             INTEGER,                               -- REFERENCES ENUM_OPENMP_TASK_STATUS(id)
     nextTaskId                  INTEGER                                -- ID of the task that is being switched in.
 );
 CREATE TABLE OPENMP_EVENT_KIND_CANCEL (
     start                       INTEGER   NOT NULL,                    -- Event start timestamp (ns).
     end                         INTEGER   NOT NULL,                    -- Event end timestamp (ns).
     eventClass                  INTEGER   NOT NULL,                    -- REFERENCES ENUM_NSYS_EVENT_CLASS(id)
     globalTid                   INTEGER,                               -- Serialized GlobalId.
     correlationId               INTEGER,                               -- Currently unused.
     nameId                      INTEGER   NOT NULL,                    -- REFERENCES StringIds(id) -- Event name
     eventKind                   INTEGER,                               -- REFERENCES ENUM_OPENMP_EVENT_KIND(id)
     taskId                      INTEGER                                -- ID of the task that is being cancelled.
 );
 CREATE TABLE OPENMP_EVENT_KIND_MUTEX_WAIT (
     start                       INTEGER   NOT NULL,                    -- Event start timestamp (ns).
     end                         INTEGER   NOT NULL,                    -- Event end timestamp (ns).
     eventClass                  INTEGER   NOT NULL,                    -- REFERENCES ENUM_NSYS_EVENT_CLASS(id)
     globalTid                   INTEGER,                               -- Serialized GlobalId.
     correlationId               INTEGER,                               -- Currently unused.
     nameId                      INTEGER   NOT NULL,                    -- REFERENCES StringIds(id) -- Event name
     eventKind                   INTEGER,                               -- REFERENCES ENUM_OPENMP_EVENT_KIND(id)
     kind                        INTEGER,                               -- REFERENCES ENUM_OPENMP_MUTEX(id)
     waitId                      INTEGER,                               -- ID indicating the object being waited.
     taskId                      INTEGER                                -- ID of the task that this event belongs to.
 );
 CREATE TABLE OPENMP_EVENT_KIND_CRITICAL_SECTION (
     start                       INTEGER   NOT NULL,                    -- Event start timestamp (ns).
     end                         INTEGER   NOT NULL,                    -- Event end timestamp (ns).
     eventClass                  INTEGER   NOT NULL,                    -- REFERENCES ENUM_NSYS_EVENT_CLASS(id)
     globalTid                   INTEGER,                               -- Serialized GlobalId.
     correlationId               INTEGER,                               -- Currently unused.
     nameId                      INTEGER   NOT NULL,                    -- REFERENCES StringIds(id) -- Event name
     eventKind                   INTEGER,                               -- REFERENCES ENUM_OPENMP_EVENT_KIND(id)
     kind                        INTEGER,                               -- REFERENCES ENUM_OPENMP_MUTEX(id)
     waitId                      INTEGER                                -- ID indicating the object being held.
 );
 CREATE TABLE OPENMP_EVENT_KIND_MUTEX_RELEASED (
     start                       INTEGER   NOT NULL,                    -- Event start timestamp (ns).
     end                         INTEGER   NOT NULL,                    -- Event end timestamp (ns).
     eventClass                  INTEGER   NOT NULL,                    -- REFERENCES ENUM_NSYS_EVENT_CLASS(id)
     globalTid                   INTEGER,                               -- Serialized GlobalId.
     correlationId               INTEGER,                               -- Currently unused.
     nameId                      INTEGER   NOT NULL,                    -- REFERENCES StringIds(id) -- Event name
     eventKind                   INTEGER,                               -- REFERENCES ENUM_OPENMP_EVENT_KIND(id)
     kind                        INTEGER,                               -- REFERENCES ENUM_OPENMP_MUTEX(id)
     waitId                      INTEGER,                               -- ID indicating the object being released.
     taskId                      INTEGER                                -- ID of the task that this event belongs to.
 );
 CREATE TABLE OPENMP_EVENT_KIND_LOCK_INIT (
     start                       INTEGER   NOT NULL,                    -- Event start timestamp (ns).
     end                         INTEGER   NOT NULL,                    -- Event end timestamp (ns).
     eventClass                  INTEGER   NOT NULL,                    -- REFERENCES ENUM_NSYS_EVENT_CLASS(id)
     globalTid                   INTEGER,                               -- Serialized GlobalId.
     correlationId               INTEGER,                               -- Currently unused.
     nameId                      INTEGER   NOT NULL,                    -- REFERENCES StringIds(id) -- Event name
     eventKind                   INTEGER,                               -- REFERENCES ENUM_OPENMP_EVENT_KIND(id)
     kind                        INTEGER,                               -- REFERENCES ENUM_OPENMP_MUTEX(id)
     waitId                      INTEGER                                -- ID indicating object being created/destroyed.
 );
 CREATE TABLE OPENMP_EVENT_KIND_LOCK_DESTROY (
     start                       INTEGER   NOT NULL,                    -- Event start timestamp (ns).
     end                         INTEGER   NOT NULL,                    -- Event end timestamp (ns).
     eventClass                  INTEGER   NOT NULL,                    -- REFERENCES ENUM_NSYS_EVENT_CLASS(id)
     globalTid                   INTEGER,                               -- Serialized GlobalId.
     correlationId               INTEGER,                               -- Currently unused.
     nameId                      INTEGER   NOT NULL,                    -- REFERENCES StringIds(id) -- Event name
     eventKind                   INTEGER,                               -- REFERENCES ENUM_OPENMP_EVENT_KIND(id)
     kind                        INTEGER,                               -- REFERENCES ENUM_OPENMP_MUTEX(id)
     waitId                      INTEGER                                -- ID indicating object being created/destroyed.
 );
 CREATE TABLE OPENMP_EVENT_KIND_WORKSHARE (
     start                       INTEGER   NOT NULL,                    -- Event start timestamp (ns).
     end                         INTEGER   NOT NULL,                    -- Event end timestamp (ns).
     eventClass                  INTEGER   NOT NULL,                    -- REFERENCES ENUM_NSYS_EVENT_CLASS(id)
     globalTid                   INTEGER,                               -- Serialized GlobalId.
     correlationId               INTEGER,                               -- Currently unused.
     nameId                      INTEGER   NOT NULL,                    -- REFERENCES StringIds(id) -- Event name
     eventKind                   INTEGER,                               -- REFERENCES ENUM_OPENMP_EVENT_KIND(id)
     kind                        INTEGER,                               -- REFERENCES ENUM_OPENMP_WORK(id)
     parallelId                  INTEGER,                               -- ID of the parallel region that this event belongs to.
     taskId                      INTEGER,                               -- ID of the task that this event belongs to.
     count                       INTEGER                                -- Measure of the quantity of work involved in the region.
 );
 CREATE TABLE OPENMP_EVENT_KIND_DISPATCH (
     start                       INTEGER   NOT NULL,                    -- Event start timestamp (ns).
     end                         INTEGER   NOT NULL,                    -- Event end timestamp (ns).
     eventClass                  INTEGER   NOT NULL,                    -- REFERENCES ENUM_NSYS_EVENT_CLASS(id)
     globalTid                   INTEGER,                               -- Serialized GlobalId.
     correlationId               INTEGER,                               -- Currently unused.
     nameId                      INTEGER   NOT NULL,                    -- REFERENCES StringIds(id) -- Event name
     eventKind                   INTEGER,                               -- REFERENCES ENUM_OPENMP_EVENT_KIND(id)
     kind                        INTEGER,                               -- REFERENCES ENUM_OPENMP_DISPATCH(id)
     parallelId                  INTEGER,                               -- ID of the parallel region that this event belongs to.
     taskId                      INTEGER                                -- ID of the task that this event belongs to.
 );
 CREATE TABLE OPENMP_EVENT_KIND_FLUSH (
     start                       INTEGER   NOT NULL,                    -- Event start timestamp (ns).
     end                         INTEGER   NOT NULL,                    -- Event end timestamp (ns).
     eventClass                  INTEGER   NOT NULL,                    -- REFERENCES ENUM_NSYS_EVENT_CLASS(id)
     globalTid                   INTEGER,                               -- Serialized GlobalId.
     correlationId               INTEGER,                               -- Currently unused.
     nameId                      INTEGER   NOT NULL,                    -- REFERENCES StringIds(id) -- Event name
     eventKind                   INTEGER,                               -- REFERENCES ENUM_OPENMP_EVENT_KIND(id)
     threadId                    INTEGER                                -- ID of the thread that this event belongs to.
 );
 CREATE TABLE D3D11_PIX_DEBUG_API (
     -- D3D11 debug marker events.

     start                       INTEGER   NOT NULL,                    -- Event start timestamp (ns).
     end                         INTEGER   NOT NULL,                    -- Event end timestamp (ns).
     globalTid                   INTEGER,                               -- Serialized GlobalId.
     correlationId               INTEGER,                               -- First ID matching an API call to GPU workloads.
     endCorrelationId            INTEGER,                               -- Last ID matching an API call to GPU workloads.
     nameId                      INTEGER   NOT NULL,                    -- REFERENCES StringIds(id) -- Function name
     shortContextId              INTEGER,                               -- Short form of the COM interface object address.
     frameId                     INTEGER,                               -- Index of the graphics frame starting from 1.
     color                       INTEGER,                               -- Encoded ARGB color value.
     textId                      INTEGER                                -- REFERENCES StringIds(id) -- PIX marker text
 );
 CREATE TABLE D3D12_PIX_DEBUG_API (
     -- D3D12 debug marker events.

     start                       INTEGER   NOT NULL,                    -- Event start timestamp (ns).
     end                         INTEGER   NOT NULL,                    -- Event end timestamp (ns).
     globalTid                   INTEGER,                               -- Serialized GlobalId.
     correlationId               INTEGER,                               -- First ID matching an API call to GPU workloads.
     endCorrelationId            INTEGER,                               -- Last ID matching an API call to GPU workloads.
     nameId                      INTEGER   NOT NULL,                    -- REFERENCES StringIds(id) -- Function name
     shortContextId              INTEGER,                               -- Short form of the COM interface object address.
     frameId                     INTEGER,                               -- Index of the graphics frame starting from 1.
     color                       INTEGER,                               -- Encoded ARGB color value.
     textId                      INTEGER,                               -- REFERENCES StringIds(id) -- PIX marker text
     commandListType             INTEGER,                               -- REFERENCES ENUM_D3D12_CMD_LIST_TYPE(id)
     objectNameId                INTEGER,                               -- REFERENCES StringIds(id) -- D3D12 object name
     longContextId               INTEGER                                -- Long form of the COM interface object address.
 );
 CREATE TABLE WDDM_EVICT_ALLOCATION_EVENTS (
     -- Raw ETW EvictAllocation events.

     start                       INTEGER   NOT NULL,                    -- Event start timestamp (ns).
     end                         INTEGER   NOT NULL,                    -- Event end timestamp (ns).
     globalTid                   INTEGER,                               -- Serialized GlobalId.
     gpu                         INTEGER   NOT NULL,                    -- GPU index.
     allocationHandle            INTEGER   NOT NULL                     -- Global allocation handle.
 );
 CREATE TABLE WDDM_PAGING_QUEUE_PACKET_START_EVENTS (
     -- Raw ETW PagingQueuePacketStart events.

     start                       INTEGER   NOT NULL,                    -- Event start timestamp (ns).
     end                         INTEGER   NOT NULL,                    -- Event end timestamp (ns).
     globalTid                   INTEGER,                               -- Serialized GlobalId.
     gpu                         INTEGER   NOT NULL,                    -- GPU index.
     dxgDevice                   INTEGER,                               -- Address of an IDXGIDevice.
     dxgAdapter                  INTEGER,                               -- Address of an IDXGIAdapter.
     pagingQueue                 INTEGER   NOT NULL,                    -- Address of the paging queue.
     pagingQueuePacket           INTEGER   NOT NULL,                    -- Address of the paging queue packet.
     sequenceId                  INTEGER   NOT NULL,                    -- Internal sequence starting from 0.
     alloc                       INTEGER,                               -- Allocation handle.
     vidMmOpType                 INTEGER   NOT NULL,                    -- REFERENCES ENUM_WDDM_VIDMM_OP_TYPE(id)
     pagingQueueType             INTEGER   NOT NULL                     -- REFERENCES ENUM_WDDM_PAGING_QUEUE_TYPE(id)
 );
 CREATE TABLE WDDM_PAGING_QUEUE_PACKET_STOP_EVENTS (
     -- Raw ETW PagingQueuePacketStop events.

     start                       INTEGER   NOT NULL,                    -- Event start timestamp (ns).
     end                         INTEGER   NOT NULL,                    -- Event end timestamp (ns).
     globalTid                   INTEGER,                               -- Serialized GlobalId.
     gpu                         INTEGER   NOT NULL,                    -- GPU index.
     pagingQueue                 INTEGER   NOT NULL,                    -- Address of the paging queue.
     pagingQueuePacket           INTEGER   NOT NULL,                    -- Address of the paging queue packet.
     sequenceId                  INTEGER   NOT NULL                     -- Internal sequence starting from 0.
 );
 CREATE TABLE WDDM_PAGING_QUEUE_PACKET_INFO_EVENTS (
     -- Raw ETW PagingQueuePacketInfo events.

     start                       INTEGER   NOT NULL,                    -- Event start timestamp (ns).
     end                         INTEGER   NOT NULL,                    -- Event end timestamp (ns).
     globalTid                   INTEGER,                               -- Serialized GlobalId.
     gpu                         INTEGER   NOT NULL,                    -- GPU index.
     pagingQueue                 INTEGER   NOT NULL,                    -- Address of the paging queue.
     pagingQueuePacket           INTEGER   NOT NULL,                    -- Address of the paging queue packet.
     sequenceId                  INTEGER   NOT NULL                     -- Internal sequence starting from 0.
 );
 CREATE TABLE WDDM_QUEUE_PACKET_START_EVENTS (
     -- Raw ETW QueuePacketStart events.

     start                       INTEGER   NOT NULL,                    -- Event start timestamp (ns).
     end                         INTEGER   NOT NULL,                    -- Event end timestamp (ns).
     globalTid                   INTEGER,                               -- Serialized GlobalId.
     gpu                         INTEGER   NOT NULL,                    -- GPU index.
     context                     INTEGER   NOT NULL,                    -- The context ID of WDDM queue.
     dmaBufferSize               INTEGER   NOT NULL,                    -- The dma buffer size.
     dmaBuffer                   INTEGER   NOT NULL,                    -- The reported address of dma buffer.
     queuePacket                 INTEGER   NOT NULL,                    -- The address of queue packet.
     progressFenceValue          INTEGER   NOT NULL,                    -- The fence value.
     packetType                  INTEGER   NOT NULL,                    -- REFERENCES ENUM_WDDM_PACKET_TYPE(id)
     submitSequence              INTEGER   NOT NULL,                    -- Internal sequence starting from 1.
     allocationListSize          INTEGER   NOT NULL,                    -- The number of allocations referenced.
     patchLocationListSize       INTEGER   NOT NULL,                    -- The number of patch locations.
     present                     INTEGER   NOT NULL,                    -- True or False if the packet is a present packet.
     engineType                  INTEGER   NOT NULL,                    -- REFERENCES ENUM_WDDM_ENGINE_TYPE(id)
     syncObject                  INTEGER                                -- The address of fence object.
 );
 CREATE TABLE WDDM_QUEUE_PACKET_STOP_EVENTS (
     -- Raw ETW QueuePacketStop events.

     start                       INTEGER   NOT NULL,                    -- Event start timestamp (ns).
     end                         INTEGER   NOT NULL,                    -- Event end timestamp (ns).
     globalTid                   INTEGER,                               -- Serialized GlobalId.
     gpu                         INTEGER   NOT NULL,                    -- GPU index.
     context                     INTEGER   NOT NULL,                    -- The context ID of WDDM queue.
     queuePacket                 INTEGER   NOT NULL,                    -- The address of queue packet.
     packetType                  INTEGER   NOT NULL,                    -- REFERENCES ENUM_WDDM_PACKET_TYPE(id)
     submitSequence              INTEGER   NOT NULL,                    -- Internal sequence starting from 1.
     preempted                   INTEGER   NOT NULL,                    -- True or False if the packet is preempted.
     timeouted                   INTEGER   NOT NULL,                    -- True or False if the packet is timeouted.
     engineType                  INTEGER   NOT NULL                     -- REFERENCES ENUM_WDDM_ENGINE_TYPE(id)
 );
 CREATE TABLE WDDM_QUEUE_PACKET_INFO_EVENTS (
     -- Raw ETW QueuePacketInfo events.

     start                       INTEGER   NOT NULL,                    -- Event start timestamp (ns).
     end                         INTEGER   NOT NULL,                    -- Event end timestamp (ns).
     globalTid                   INTEGER,                               -- Serialized GlobalId.
     gpu                         INTEGER   NOT NULL,                    -- GPU index.
     context                     INTEGER   NOT NULL,                    -- The context ID of WDDM queue.
     packetType                  INTEGER   NOT NULL,                    -- REFERENCES ENUM_WDDM_PACKET_TYPE(id)
     submitSequence              INTEGER   NOT NULL,                    -- Internal sequence starting from 1.
     engineType                  INTEGER   NOT NULL                     -- REFERENCES ENUM_WDDM_ENGINE_TYPE(id)
 );
 CREATE TABLE WDDM_DMA_PACKET_START_EVENTS (
     -- Raw ETW DmaPacketStart events.

     start                       INTEGER   NOT NULL,                    -- Event start timestamp (ns).
     end                         INTEGER   NOT NULL,                    -- Event end timestamp (ns).
     globalTid                   INTEGER,                               -- Serialized GlobalId.
     gpu                         INTEGER   NOT NULL,                    -- GPU index.
     context                     INTEGER   NOT NULL,                    -- The context ID of WDDM queue.
     queuePacketContext          INTEGER   NOT NULL,                    -- The queue packet context.
     uliSubmissionId             INTEGER   NOT NULL,                    -- The queue packet submission ID.
     dmaBuffer                   INTEGER   NOT NULL,                    -- The reported address of dma buffer.
     packetType                  INTEGER   NOT NULL,                    -- REFERENCES ENUM_WDDM_PACKET_TYPE(id)
     ulQueueSubmitSequence       INTEGER   NOT NULL,                    -- Internal sequence starting from 1.
     quantumStatus               INTEGER   NOT NULL,                    -- The quantum Status.
     engineType                  INTEGER   NOT NULL                     -- REFERENCES ENUM_WDDM_ENGINE_TYPE(id)
 );
 CREATE TABLE WDDM_DMA_PACKET_STOP_EVENTS (
     -- Raw ETW DmaPacketStop events.

     start                       INTEGER   NOT NULL,                    -- Event start timestamp (ns).
     end                         INTEGER   NOT NULL,                    -- Event end timestamp (ns).
     globalTid                   INTEGER,                               -- Serialized GlobalId.
     gpu                         INTEGER   NOT NULL,                    -- GPU index.
     context                     INTEGER   NOT NULL,                    -- The context ID of WDDM queue.
     uliCompletionId             INTEGER   NOT NULL,                    -- The queue packet completion ID.
     packetType                  INTEGER   NOT NULL,                    -- REFERENCES ENUM_WDDM_PACKET_TYPE(id)
     ulQueueSubmitSequence       INTEGER   NOT NULL,                    -- Internal sequence starting from 1.
     preempted                   INTEGER   NOT NULL,                    -- True or False if the packet is preempted.
     engineType                  INTEGER   NOT NULL                     -- REFERENCES ENUM_WDDM_ENGINE_TYPE(id)
 );
 CREATE TABLE WDDM_DMA_PACKET_INFO_EVENTS (
     -- Raw ETW DmaPacketInfo events.

     start                       INTEGER   NOT NULL,                    -- Event start timestamp (ns).
     end                         INTEGER   NOT NULL,                    -- Event end timestamp (ns).
     globalTid                   INTEGER,                               -- Serialized GlobalId.
     gpu                         INTEGER   NOT NULL,                    -- GPU index.
     context                     INTEGER   NOT NULL,                    -- The context ID of WDDM queue.
     uliCompletionId             INTEGER   NOT NULL,                    -- The queue packet completion ID.
     faultedVirtualAddress       INTEGER   NOT NULL,                    -- The virtual address of faulted process.
     faultedProcessHandle        INTEGER   NOT NULL,                    -- The address of faulted process.
     packetType                  INTEGER   NOT NULL,                    -- REFERENCES ENUM_WDDM_PACKET_TYPE(id)
     ulQueueSubmitSequence       INTEGER   NOT NULL,                    -- Internal sequence starting from 1.
     interruptType               INTEGER   NOT NULL,                    -- REFERENCES ENUM_WDDM_INTERRUPT_TYPE(id)
     quantumStatus               INTEGER   NOT NULL,                    -- The quantum Status.
     pageFaultFlags              INTEGER   NOT NULL,                    -- The page fault flag ID.
     engineType                  INTEGER   NOT NULL                     -- REFERENCES ENUM_WDDM_ENGINE_TYPE(id)
 );
 CREATE TABLE WDDM_HW_QUEUE_EVENTS (
     -- Raw ETW HwQueueStart events.

     start                       INTEGER   NOT NULL,                    -- Event start timestamp (ns).
     end                         INTEGER   NOT NULL,                    -- Event end timestamp (ns).
     globalTid                   INTEGER,                               -- Serialized GlobalId.
     gpu                         INTEGER   NOT NULL,                    -- GPU index.
     context                     INTEGER   NOT NULL,                    -- The context ID of WDDM queue.
     hwQueue                     INTEGER   NOT NULL,                    -- The address of HW queue.
     parentDxgHwQueue            INTEGER   NOT NULL                     -- The address of parent Dxg HW queue.
 );
 CREATE TABLE NVVIDEO_ENCODER_API (
     -- NV Video Encoder API traced to gather information about NVIDIA Video Codek SDK Encoder APIs.

     start                       INTEGER   NOT NULL,                    -- Event start timestamp (ns).
     end                         INTEGER   NOT NULL,                    -- Event end timestamp (ns).
     eventClass                  INTEGER   NOT NULL,                    -- REFERENCES ENUM_NSYS_EVENT_CLASS(id)
     globalTid                   INTEGER,                               -- Serialized GlobalId.
     nameId                      INTEGER   NOT NULL                     -- REFERENCES StringIds(id) -- Function name
 );
 CREATE TABLE NVVIDEO_DECODER_API (
     -- NV Video Encoder API traced to gather information about NVIDIA Video Codek SDK Decoder APIs.

     start                       INTEGER   NOT NULL,                    -- Event start timestamp (ns).
     end                         INTEGER   NOT NULL,                    -- Event end timestamp (ns).
     eventClass                  INTEGER   NOT NULL,                    -- REFERENCES ENUM_NSYS_EVENT_CLASS(id)
     globalTid                   INTEGER,                               -- Serialized GlobalId.
     nameId                      INTEGER   NOT NULL                     -- REFERENCES StringIds(id) -- Function name
 );
 CREATE TABLE NVVIDEO_JPEG_API (
     -- NV Video Encoder API traced to gather information about NVIDIA Video Codek SDK JPEG APIs.

     start                       INTEGER   NOT NULL,                    -- Event start timestamp (ns).
     end                         INTEGER   NOT NULL,                    -- Event end timestamp (ns).
     eventClass                  INTEGER   NOT NULL,                    -- REFERENCES ENUM_NSYS_EVENT_CLASS(id)
     globalTid                   INTEGER,                               -- Serialized GlobalId.
     nameId                      INTEGER   NOT NULL                     -- REFERENCES StringIds(id) -- Function name
 );
 CREATE TABLE GPU_MEMORY_BUDGET_EVENTS (
     -- Raw ETW VidMmProcessBudgetChange events.

     timestamp                   INTEGER   NOT NULL,                    -- Event start timestamp (ns).
     globalTid                   INTEGER,                               -- Serialized GlobalId.
     gpu                         INTEGER   NOT NULL,                    -- GPU index.
     newBudget                   INTEGER,                               -- The new budget size in bytes.
     segmentGroup                INTEGER                                -- The segment group ID.
 );
 CREATE TABLE GPU_MEMORY_USAGE_EVENTS (
     -- Raw ETW VidMmProcessUsageChange events.

     timestamp                   INTEGER   NOT NULL,                    -- Event start timestamp (ns).
     globalTid                   INTEGER,                               -- Serialized GlobalId.
     gpu                         INTEGER   NOT NULL,                    -- GPU index.
     newUsage                    INTEGER,                               -- The new usage size in bytes.
     segmentGroup                INTEGER                                -- The segment group ID.
 );
 CREATE TABLE DEMOTED_BYTES_EVENTS (
     -- Raw ETW VidMmProcessDemotedCommitmentChange events.

     timestamp                   INTEGER   NOT NULL,                    -- Event start timestamp (ns).
     globalTid                   INTEGER,                               -- Serialized GlobalId.
     gpu                         INTEGER   NOT NULL,                    -- GPU index.
     commitment                  INTEGER                                -- Total demoted bytes.
 );
 CREATE TABLE TOTAL_BYTES_RESIDENT_IN_SEGMENT_EVENTS (
     -- Raw ETW TotalBytesResidentInSegment events.

     timestamp                   INTEGER   NOT NULL,                    -- Event start timestamp (ns).
     globalTid                   INTEGER,                               -- Serialized GlobalId.
     gpu                         INTEGER   NOT NULL,                    -- GPU index.
     totalBytesResident          INTEGER,                               -- Total bytes resident in segment.
     segmentGroup                INTEGER,                               -- The segment group ID.
     segmentId                   INTEGER                                -- The segment ID.
 );
 CREATE TABLE MEMORY_TRANSFER_EVENTS (
     -- Raw ETW Memory Transfer events.

     start                       INTEGER   NOT NULL,                    -- Event start timestamp (ns).
     globalTid                   INTEGER,                               -- Serialized GlobalId.
     gpu                         INTEGER,                               -- GPU index.
     taskId                      INTEGER   NOT NULL,                    -- The event task ID.
     eventId                     INTEGER   NOT NULL,                    -- Event ID.
     allocationGlobalHandle      INTEGER   NOT NULL,                    -- Address of the global allocation handle.
     dmaBuffer                   INTEGER   NOT NULL,                    -- The reported address of dma buffer.
     size                        INTEGER   NOT NULL,                    -- The size of the dma buffer in bytes.
     offset                      INTEGER   NOT NULL,                    -- The offset from the start of the reported dma buffer in bytes.
     memoryTransferType          INTEGER   NOT NULL                     -- REFERENCES ENUM_ETW_MEMORY_TRANSFER_TYPE(id)
 );
 CREATE TABLE NV_LOAD_BALANCE_MASTER_EVENTS (
     -- Raw ETW NV-wgf2um LoadBalanceMaster events.

     start                       INTEGER   NOT NULL,                    -- Event start timestamp (ns).
     end                         INTEGER   NOT NULL,                    -- Event end timestamp (ns).
     globalTid                   INTEGER   NOT NULL,                    -- Serialized GlobalId.
     gpu                         INTEGER   NOT NULL,                    -- GPU index.
     eventId                     INTEGER   NOT NULL,                    -- Event ID.
     task                        TEXT      NOT NULL,                    -- The task name.
     frameCount                  INTEGER   NOT NULL,                    -- The frame ID.
     frameTime                   REAL      NOT NULL,                    -- Frame duration.
     averageFrameTime            REAL      NOT NULL,                    -- Average of frame duration.
     averageLatency              REAL      NOT NULL,                    -- Average of latency.
     minLatency                  REAL      NOT NULL,                    -- The minimum latency.
     averageQueuedFrames         REAL      NOT NULL,                    -- Average number of queued frames.
     totalActiveMs               REAL      NOT NULL,                    -- Total active time in milliseconds.
     totalIdleMs                 REAL      NOT NULL,                    -- Total idle time in milliseconds.
     idlePercent                 REAL      NOT NULL,                    -- The percentage of idle time.
     isGPUAlmostOneFrameAhead    INTEGER   NOT NULL                     -- True or False if GPU is almost one frame ahead.
 );
 CREATE TABLE NV_LOAD_BALANCE_EVENTS (
     -- Raw ETW NV-wgf2um LoadBalance events.

     start                       INTEGER   NOT NULL,                    -- Event start timestamp (ns).
     end                         INTEGER   NOT NULL,                    -- Event end timestamp (ns).
     globalTid                   INTEGER   NOT NULL,                    -- Serialized GlobalId.
     gpu                         INTEGER   NOT NULL,                    -- GPU index.
     eventId                     INTEGER   NOT NULL,                    -- Event ID.
     task                        TEXT      NOT NULL,                    -- The task name.
     averageFPS                  REAL      NOT NULL,                    -- Average frame per second.
     queuedFrames                REAL      NOT NULL,                    -- The amount of queued frames.
     averageQueuedFrames         REAL      NOT NULL,                    -- Average number of queued frames.
     currentCPUTime              REAL      NOT NULL,                    -- The current CPU time.
     averageCPUTime              REAL      NOT NULL,                    -- Average CPU time.
     averageStallTime            REAL      NOT NULL,                    -- Average of stall time.
     averageCPUIdleTime          REAL      NOT NULL,                    -- Average CPU idle time.
     isGPUAlmostOneFrameAhead    INTEGER   NOT NULL                     -- True or False if GPU is almost one frame ahead.
 );
 CREATE TABLE PROCESSES (
     -- Names and identifiers of processes captured in the report.

     globalPid                   INTEGER,                               -- Serialized GlobalId.
     pid                         INTEGER,                               -- The process ID.
     name                        TEXT                                   -- The process name.
 );
 CREATE TABLE CUPTI_ACTIVITY_KIND_OPENACC_DATA (
     -- OpenACC data events collected using CUPTI.

     start                       INTEGER   NOT NULL,                    -- Event start timestamp (ns).
     end                         INTEGER   NOT NULL,                    -- Event end timestamp (ns).
     nameId                      INTEGER   NOT NULL,                    -- REFERENCES StringIds(id) -- Event name
     globalTid                   INTEGER,                               -- Serialized GlobalId.
     eventKind                   INTEGER   NOT NULL,                    -- REFERENCES ENUM_OPENACC_EVENT_KIND(id)
     DeviceType                  INTEGER   NOT NULL,                    -- REFERENCES ENUM_OPENACC_DEVICE(id)
     lineNo                      INTEGER   NOT NULL,                    -- Line number of the directive or program construct.
     cuDeviceId                  INTEGER   NOT NULL,                    -- CUDA device ID. Valid only if deviceType is acc_device_nvidia.
     cuContextId                 INTEGER   NOT NULL,                    -- CUDA context ID. Valid only if deviceType is acc_device_nvidia.
     cuStreamId                  INTEGER   NOT NULL,                    -- CUDA stream ID. Valid only if deviceType is acc_device_nvidia.
     srcFile                     INTEGER,                               -- REFERENCES StringIds(id) -- Source file name or path
     funcName                    INTEGER,                               -- REFERENCES StringIds(id) -- Function in which event occurred
     bytes                       INTEGER,                               -- Number of bytes.
     varName                     INTEGER                                -- REFERENCES StringIds(id) -- Variable name
 );
 CREATE TABLE CUPTI_ACTIVITY_KIND_OPENACC_LAUNCH (
     -- OpenACC launch events collected using CUPTI.

     start                       INTEGER   NOT NULL,                    -- Event start timestamp (ns).
     end                         INTEGER   NOT NULL,                    -- Event end timestamp (ns).
     nameId                      INTEGER   NOT NULL,                    -- REFERENCES StringIds(id) -- Event name
     globalTid                   INTEGER,                               -- Serialized GlobalId.
     eventKind                   INTEGER   NOT NULL,                    -- REFERENCES ENUM_OPENACC_EVENT_KIND(id)
     DeviceType                  INTEGER   NOT NULL,                    -- REFERENCES ENUM_OPENACC_DEVICE(id)
     lineNo                      INTEGER   NOT NULL,                    -- Line number of the directive or program construct.
     cuDeviceId                  INTEGER   NOT NULL,                    -- CUDA device ID. Valid only if deviceType is acc_device_nvidia.
     cuContextId                 INTEGER   NOT NULL,                    -- CUDA context ID. Valid only if deviceType is acc_device_nvidia.
     cuStreamId                  INTEGER   NOT NULL,                    -- CUDA stream ID. Valid only if deviceType is acc_device_nvidia.
     srcFile                     INTEGER,                               -- REFERENCES StringIds(id) -- Source file name or path
     funcName                    INTEGER,                               -- REFERENCES StringIds(id) -- Function in which event occurred
     numGangs                    INTEGER,                               -- Number of gangs created for this kernel launch.
     numWorkers                  INTEGER,                               -- Number of workers created for this kernel launch.
     vectorLength                INTEGER,                               -- Number of vector lanes created for this kernel launch.
     kernelName                  INTEGER                                -- REFERENCES StringIds(id) -- Kernel name
 );
 CREATE TABLE CUPTI_ACTIVITY_KIND_OPENACC_OTHER (
     -- OpenACC other events collected using CUPTI.

     start                       INTEGER   NOT NULL,                    -- Event start timestamp (ns).
     end                         INTEGER   NOT NULL,                    -- Event end timestamp (ns).
     nameId                      INTEGER   NOT NULL,                    -- REFERENCES StringIds(id) -- Event name
     globalTid                   INTEGER,                               -- Serialized GlobalId.
     eventKind                   INTEGER   NOT NULL,                    -- REFERENCES ENUM_OPENACC_EVENT_KIND(id)
     DeviceType                  INTEGER   NOT NULL,                    -- REFERENCES ENUM_OPENACC_DEVICE(id)
     lineNo                      INTEGER   NOT NULL,                    -- Line number of the directive or program construct.
     cuDeviceId                  INTEGER   NOT NULL,                    -- CUDA device ID. Valid only if deviceType is acc_device_nvidia.
     cuContextId                 INTEGER   NOT NULL,                    -- CUDA context ID. Valid only if deviceType is acc_device_nvidia.
     cuStreamId                  INTEGER   NOT NULL,                    -- CUDA stream ID. Valid only if deviceType is acc_device_nvidia.
     srcFile                     INTEGER,                               -- REFERENCES StringIds(id) -- Source file name or path
     funcName                    INTEGER                                -- REFERENCES StringIds(id) -- Function in which event occurred
 );
 CREATE TABLE NET_NIC_METRIC (
     start                       INTEGER   NOT NULL,                    -- Event start timestamp (ns).
     end                         INTEGER   NOT NULL,                    -- Event end timestamp (ns).
     globalId                    INTEGER   NOT NULL,                    -- Serialized GlobalId.
     metricsListId               INTEGER   NOT NULL,                    -- REFERENCES TARGET_INFO_NETWORK_METRICS(metricsListId)
     metricsIdx                  INTEGER   NOT NULL,                    -- REFERENCES TARGET_INFO_NETWORK_METRICS(metricsIdx)
     value                       INTEGER   NOT NULL                     -- Counter data value
 );
 CREATE TABLE NET_IB_SWITCH_METRIC (
     start                       INTEGER   NOT NULL,                    -- Event start timestamp (ns).
     end                         INTEGER   NOT NULL,                    -- Event end timestamp (ns).
     globalId                    INTEGER   NOT NULL,                    -- Serialized GlobalId.
     metricsListId               INTEGER   NOT NULL,                    -- REFERENCES TARGET_INFO_NETWORK_METRICS(metricsListId)
     metricsIdx                  INTEGER   NOT NULL,                    -- REFERENCES TARGET_INFO_NETWORK_METRICS(metricsIdx)
     value                       INTEGER   NOT NULL                     -- Counter data value
 );
 CREATE TABLE PMU_EVENTS (
     -- CPU Core events.

     start                       INTEGER   NOT NULL,                    -- Event start timestamp (ns).
     end                         INTEGER   NOT NULL,                    -- Event end timestamp (ns).
     globalVm                    INTEGER   NOT NULL,                    -- Serialized GlobalId.
     cpu                         INTEGER   NOT NULL,                    -- CPU ID
     counter_id                  INTEGER                                -- REFERENCES PMU_EVENT_COUNTERS(id)
 );
 CREATE TABLE PMU_EVENT_COUNTERS (
     -- CPU Core events counters.

     id                          INTEGER   NOT NULL,
     idx                         INTEGER   NOT NULL,                    -- REFERENCES PMU_EVENT_REQUESTS(id).
     value                       INTEGER   NOT NULL                     -- Counter data value
 );
 CREATE TABLE TRACE_PROCESS_EVENT_NVMEDIA (
     start                       INTEGER   NOT NULL,                    -- Event start timestamp (ns).
     end                         INTEGER   NOT NULL,                    -- Event end timestamp (ns).
     eventClass                  INTEGER   NOT NULL,                    -- REFERENCES ENUM_NSYS_EVENT_CLASS(id)
     globalTid                   INTEGER,                               -- Serialized GlobalId.
     nameId                      INTEGER   NOT NULL,                    -- REFERENCES StringIds(id) -- Function name
     correlationId               INTEGER                                -- First ID matching an API call to GPU workloads.
 );
 CREATE TABLE UNCORE_PMU_EVENTS (
     -- PMU Uncore events.

     start                       INTEGER   NOT NULL,                    -- Event start timestamp (ns).
     end                         INTEGER   NOT NULL,                    -- Event end timestamp (ns).
     globalVm                    INTEGER   NOT NULL,                    -- Serialized GlobalId.
     clusterId                   INTEGER,                               -- Cluster ID.
     counterId                   INTEGER                                -- REFERENCES UNCORE_PMU_EVENT_VALUES(id).
 );
 CREATE TABLE UNCORE_PMU_EVENT_VALUES (
     -- Uncore events values.

     id                          INTEGER   NOT NULL,
     type                        INTEGER   NOT NULL,                    -- REFERENCES ENUM_NSYS_EVENT_TYPE(id)
     value                       INTEGER   NOT NULL,                    -- Event value.
     rawId                       INTEGER   NOT NULL,                    -- Event value raw ID.
     clusterId                   INTEGER                                -- Cluster ID.
 );
 CREATE TABLE DIAGNOSTIC_EVENT (
     timestamp                   INTEGER   NOT NULL,                    -- Event timestamp (ns).
     timestampType               INTEGER   NOT NULL,                    -- REFERENCES ENUM_DIAGNOSTIC_TIMESTAMP_SOURCE(id)
     source                      INTEGER   NOT NULL,                    -- REFERENCES ENUM_DIAGNOSTIC_SOURCE_TYPE(id)
     severity                    INTEGER   NOT NULL,                    -- REFERENCES ENUM_DIAGNOSTIC_SEVERITY_LEVEL(id)
     text                        TEXT      NOT NULL,                    -- Diagnostic message text
     globalPid                   INTEGER                                -- Serialized GlobalId.
 );
```

Note

GENERIC\_EVENTS.typeId is a composite bit field that combines HW ID, VM ID,
source ID, and type ID with the following structure:

<Hardware ID:8><VM ID:8><Source ID:16><Type ID:32>

The type ID is yet another composite bit field that combines the GPU metrics
event tag and the GPU ID. To extract the latter, you need to get the lower 8 bits:

SELECT typeId & 0xFF AS gpuId FROM GENERIC\_EVENTS

<a id="sqlite-schema-event-values"></a>
### SQLite Schema Event Values

Here are the set values stored in enums in the Nsight Systems SQLite schema

**CUDA Event Class Values**

```
0 - TRACE_PROCESS_EVENT_CUDA_RUNTIME
1 - TRACE_PROCESS_EVENT_CUDA_DRIVER
13 - TRACE_PROCESS_EVENT_CUDA_EGL_DRIVER
28 - TRACE_PROCESS_EVENT_CUDNN
29 - TRACE_PROCESS_EVENT_CUBLAS
33 - TRACE_PROCESS_EVENT_CUDNN_START
34 - TRACE_PROCESS_EVENT_CUDNN_FINISH
35 - TRACE_PROCESS_EVENT_CUBLAS_START
36 - TRACE_PROCESS_EVENT_CUBLAS_FINISH
67 - TRACE_PROCESS_EVENT_CUDABACKTRACE
77 - TRACE_PROCESS_EVENT_CUDA_GRAPH_NODE_CREATION
```

See [CUPTI documentation](https://docs.nvidia.com/cupti/Cupti/index.html) for detailed information on collected event and data types.

**NVTX Event Type Values**

```
33 - NvtxCategory
34 - NvtxMark
39 - NvtxThread
59 - NvtxPushPopRange
60 - NvtxStartEndRange
75 - NvtxDomainCreate
76 - NvtxDomainDestroy
```

The difference between text and textId columns is that if an NVTX event message was passed via call to nvtxDomainRegisterString function, then the message will be available through textId field, otherwise the text field will contain the message if it was provided.

**OpenGL Events**

KHR event class values

```
62 - KhrDebugPushPopRange
63 - KhrDebugGpuPushPopRange
```

KHR source kind values

```
0x8249 - GL_DEBUG_SOURCE_THIRD_PARTY
0x824A - GL_DEBUG_SOURCE_APPLICATION
```

KHR type values

```
0x824C - GL_DEBUG_TYPE_ERROR
0x824D - GL_DEBUG_TYPE_DEPRECATED_BEHAVIOR
0x824E - GL_DEBUG_TYPE_UNDEFINED_BEHAVIOR
0x824F - GL_DEBUG_TYPE_PORTABILITY
0x8250 - GL_DEBUG_TYPE_PERFORMANCE
0x8251 - GL_DEBUG_TYPE_OTHER
0x8268 - GL_DEBUG_TYPE_MARKER
0x8269 - GL_DEBUG_TYPE_PUSH_GROUP
0x826A - GL_DEBUG_TYPE_POP_GROUP
```

KHR severity values

```
0x826B - GL_DEBUG_SEVERITY_NOTIFICATION
0x9146 - GL_DEBUG_SEVERITY_HIGH
0x9147 - GL_DEBUG_SEVERITY_MEDIUM
0x9148 - GL_DEBUG_SEVERITY_LOW
```

**OSRT Event Class Values**

OS runtime libraries can be traced to gather information about low-level userspace APIs. This traces the system call wrappers and thread synchronization interfaces exposed by the C runtime and POSIX Threads (pthread) libraries. This does not perform a complete runtime library API trace, but instead focuses on the functions that can take a long time to execute, or could potentially cause your thread be unscheduled from the CPU while waiting for an event to complete.

OSRT events may have callchains attached to them, depending on selected profiling settings. In such cases, one can use callchainId column to select relevant callchains from OSRT\_CALLCHAINS table

OSRT event class values

```
27 - TRACE_PROCESS_EVENT_OS_RUNTIME
31 - TRACE_PROCESS_EVENT_OS_RUNTIME_START
32 - TRACE_PROCESS_EVENT_OS_RUNTIME_FINISH
```

**DX12 Event Class Values**

```
41 - TRACE_PROCESS_EVENT_DX12_API
42 - TRACE_PROCESS_EVENT_DX12_WORKLOAD
43 - TRACE_PROCESS_EVENT_DX12_START
44 - TRACE_PROCESS_EVENT_DX12_FINISH
52 - TRACE_PROCESS_EVENT_DX12_DISPLAY
59 - TRACE_PROCESS_EVENT_DX12_CREATE_OBJECT
```

**PIX Event Class Values**

```
65 - TRACE_PROCESS_EVENT_DX12_DEBUG_API
75 - TRACE_PROCESS_EVENT_DX11_DEBUG_API
```

**Vulkan Event Class Values**

```
53 - TRACE_PROCESS_EVENT_VULKAN_API
54 - TRACE_PROCESS_EVENT_VULKAN_WORKLOAD
55 - TRACE_PROCESS_EVENT_VULKAN_START
56 - TRACE_PROCESS_EVENT_VULKAN_FINISH
60 - TRACE_PROCESS_EVENT_VULKAN_CREATE_OBJECT
66 - TRACE_PROCESS_EVENT_VULKAN_DEBUG_API
```

**Vulkan Flags**

```
VALID_BIT = 0x00000001
CACHE_HIT_BIT = 0x00000002
BASE_PIPELINE_ACCELERATION_BIT = 0x00000004
```

**SLI Event Class Values**

```
62 - TRACE_PROCESS_EVENT_SLI
63 - TRACE_PROCESS_EVENT_SLI_START
64 - TRACE_PROCESS_EVENT_SLI_FINISH
```

**SLI Transfer Info Values**

```
0 - P2P_SKIPPED
1 - P2P_EARLY_PUSH
2 - P2P_PUSH_FAILED
3 - P2P_2WAY_OR_PULL
4 - P2P_PRESENT
5 - P2P_DX12_INIT_PUSH_ON_WRITE
```

**WDDM Event Values**

VIDMM operation type values

```
0 - None
101 - RestoreSegments
102 - PurgeSegments
103 - CleanupPrimary
104 - AllocatePagingBufferResources
105 - FreePagingBufferResources
106 - ReportVidMmState
107 - RunApertureCoherencyTest
108 - RunUnmapToDummyPageTest
109 - DeferredCommand
110 - SuspendMemorySegmentAccess
111 - ResumeMemorySegmentAccess
112 - EvictAndFlush
113 - CommitVirtualAddressRange
114 - UncommitVirtualAddressRange
115 - DestroyVirtualAddressAllocator
116 - PageInDevice
117 - MapContextAllocation
118 - InitPagingProcessVaSpace
200 - CloseAllocation
202 - ComplexLock
203 - PinAllocation
204 - FlushPendingGpuAccess
205 - UnpinAllocation
206 - MakeResident
207 - Evict
208 - LockInAperture
209 - InitContextAllocation
210 - ReclaimAllocation
211 - DiscardAllocation
212 - SetAllocationPriority
1000 - EvictSystemMemoryOfferList
```

Paging queue type values

```
0 - VIDMM_PAGING_QUEUE_TYPE_UMD
1 - VIDMM_PAGING_QUEUE_TYPE_Default
2 - VIDMM_PAGING_QUEUE_TYPE_Evict
3 - VIDMM_PAGING_QUEUE_TYPE_Reclaim
```

Packet type values

```
0 - DXGKETW_RENDER_COMMAND_BUFFER
1 - DXGKETW_DEFERRED_COMMAND_BUFFER
2 - DXGKETW_SYSTEM_COMMAND_BUFFER
3 - DXGKETW_MMIOFLIP_COMMAND_BUFFER
4 - DXGKETW_WAIT_COMMAND_BUFFER
5 - DXGKETW_SIGNAL_COMMAND_BUFFER
6 - DXGKETW_DEVICE_COMMAND_BUFFER
7 - DXGKETW_SOFTWARE_COMMAND_BUFFER
```

Engine type values

```
0 - DXGK_ENGINE_TYPE_OTHER
1 - DXGK_ENGINE_TYPE_3D
2 - DXGK_ENGINE_TYPE_VIDEO_DECODE
3 - DXGK_ENGINE_TYPE_VIDEO_ENCODE
4 - DXGK_ENGINE_TYPE_VIDEO_PROCESSING
5 - DXGK_ENGINE_TYPE_SCENE_ASSEMBLY
6 - DXGK_ENGINE_TYPE_COPY
7 - DXGK_ENGINE_TYPE_OVERLAY
8 - DXGK_ENGINE_TYPE_CRYPTO
```

DMA interrupt type values

```
1 = DXGK_INTERRUPT_DMA_COMPLETED
2 = DXGK_INTERRUPT_DMA_PREEMPTED
4 = DXGK_INTERRUPT_DMA_FAULTED
9 = DXGK_INTERRUPT_DMA_PAGE_FAULTED
```

Queue type values

```
0 = Queue_Packet
1 = Dma_Packet
2 = Paging_Queue_Packet
```

**Driver Events**

Load balance event type values

```
1 - LoadBalanceEvent_GPU
8 - LoadBalanceEvent_CPU
21 - LoadBalanceMasterEvent_GPU
22 - LoadBalanceMasterEvent_CPU
```

**OpenMP Events**

OpenMP event class values

```
78 - TRACE_PROCESS_EVENT_OPENMP
79 - TRACE_PROCESS_EVENT_OPENMP_START
80 - TRACE_PROCESS_EVENT_OPENMP_FINISH
```

OpenMP event kind values

```
15 - OPENMP_EVENT_KIND_TASK_CREATE
16 - OPENMP_EVENT_KIND_TASK_SCHEDULE
17 - OPENMP_EVENT_KIND_CANCEL
20 - OPENMP_EVENT_KIND_MUTEX_RELEASED
21 - OPENMP_EVENT_KIND_LOCK_INIT
22 - OPENMP_EVENT_KIND_LOCK_DESTROY
25 - OPENMP_EVENT_KIND_DISPATCH
26 - OPENMP_EVENT_KIND_FLUSH
27 - OPENMP_EVENT_KIND_THREAD
28 - OPENMP_EVENT_KIND_PARALLEL
29 - OPENMP_EVENT_KIND_SYNC_REGION_WAIT
30 - OPENMP_EVENT_KIND_SYNC_REGION
31 - OPENMP_EVENT_KIND_TASK
32 - OPENMP_EVENT_KIND_MASTER
33 - OPENMP_EVENT_KIND_REDUCTION
34 - OPENMP_EVENT_KIND_MUTEX_WAIT
35 - OPENMP_EVENT_KIND_CRITICAL_SECTION
36 - OPENMP_EVENT_KIND_WORKSHARE
```

OpenMP thread type values

```
1 - OpenMP Initial Thread
2 - OpenMP Worker Thread
3 - OpenMP Internal Thread
4 - Unknown
```

OpenMP sync region kind values

```
1 - Barrier
2 - Implicit barrier
3 - Explicit barrier
4 - Implementation-dependent barrier
5 - Taskwait
6 - Taskgroup
```

OpenMP task kind values

```
1 - Initial task
2 - Implicit task
3 - Explicit task
```

OpenMP prior task status values

```
1 - Task completed
2 - Task yielded to another task
3 - Task was cancelled
7 - Task was switched out for other reasons
```

OpenMP mutex kind values

```
1 - Waiting for lock
2 - Testing lock
3 - Waiting for nested lock
4 - Tesing nested lock
5 - Waitng for entering critical section region
6 - Waiting for entering atomic region
7 - Waiting for entering ordered region
```

OpenMP critical section kind values

```
5 - Critical section region
6 - Atomic region
7 - Ordered region
```

OpenMP workshare kind values

```
1 - Loop region
2 - Sections region
3 - Single region (executor)
4 - Single region (waiting)
5 - Workshare region
6 - Distrubute region
7 - Taskloop region
```

OpenMP dispatch kind values

```
1 - Iteration
2 - Section
```

<a id="common-sqlite-examples"></a>
### Common SQLite Examples

**Common Helper Commands**

When utilizing sqlite3 command line tool, it’s helpful to have data printed as named columns, this can be done with:

```
.mode column
.headers on
```

Default column width is determined by the data in the first row of results. If this doesn’t work out well, you can specify widths manually.

```
.width 10 20 50
```

**Obtaining Sample Report**

CLI interface of Nsight Systems was used to profile radixSortThrust CUDA sample, then the resulting .nsys-rep file was exported using the nsys export.

```
nsys profile --trace=cuda,osrt radixSortThrust
nsys export --type sqlite report1.nsys-rep
```

**Serialized Process and Thread Identifiers**

Nsight Systems stores identifiers where events originated in serialized form. For events that have globalTid or globalPid fields exported, use the following code to extract numeric TID and PID.

```
SELECT globalTid / 0x1000000 % 0x1000000 AS PID, globalTid % 0x1000000 AS TID FROM TABLE_NAME;
```

Note: globalTid field includes both TID and PID values, while globalPid only containes the PID value.

**Correlate CUDA Kernel Launches With CUDA API Kernel Launches**

```
ALTER TABLE CUPTI_ACTIVITY_KIND_RUNTIME ADD COLUMN name TEXT;
ALTER TABLE CUPTI_ACTIVITY_KIND_RUNTIME ADD COLUMN kernelName TEXT;

UPDATE CUPTI_ACTIVITY_KIND_RUNTIME SET kernelName =
    (SELECT value FROM StringIds
    JOIN CUPTI_ACTIVITY_KIND_KERNEL AS cuda_gpu
        ON cuda_gpu.shortName = StringIds.id
        AND CUPTI_ACTIVITY_KIND_RUNTIME.correlationId = cuda_gpu.correlationId);

UPDATE CUPTI_ACTIVITY_KIND_RUNTIME SET name =
    (SELECT value FROM StringIds WHERE nameId = StringIds.id);
```

Select 10 longest CUDA API ranges that resulted in kernel execution.

```
SELECT name, kernelName, start, end FROM CUPTI_ACTIVITY_KIND_RUNTIME
    WHERE kernelName IS NOT NULL ORDER BY end - start LIMIT 10;
```

Results:

```
name                    kernelName               start       end
----------------------  -----------------------  ----------  ----------
cudaLaunchKernel_v7000  RadixSortScanBinsKernel  658863435   658868490
cudaLaunchKernel_v7000  RadixSortScanBinsKernel  609755015   609760075
cudaLaunchKernel_v7000  RadixSortScanBinsKernel  632683286   632688349
cudaLaunchKernel_v7000  RadixSortScanBinsKernel  606495356   606500439
cudaLaunchKernel_v7000  RadixSortScanBinsKernel  603114486   603119586
cudaLaunchKernel_v7000  RadixSortScanBinsKernel  802729785   802734906
cudaLaunchKernel_v7000  RadixSortScanBinsKernel  593381170   593386294
cudaLaunchKernel_v7000  RadixSortScanBinsKernel  658759955   658765090
cudaLaunchKernel_v7000  RadixSortScanBinsKernel  681549917   681555059
cudaLaunchKernel_v7000  RadixSortScanBinsKernel  717812527   717817671
```

**Remove Ranges Overlapping With Overhead**

Use the this query to count CUDA API ranges overlapping with the overhead ones.

Replace “SELECT COUNT(\*)” with “DELETE” to remove such ranges.

```
SELECT COUNT(*) FROM CUPTI_ACTIVITY_KIND_RUNTIME WHERE rowid IN
(
    SELECT cuda.rowid
    FROM PROFILER_OVERHEAD as overhead
    INNER JOIN CUPTI_ACTIVITY_KIND_RUNTIME as cuda ON
    (cuda.start BETWEEN overhead.start and overhead.end)
    OR (cuda.end BETWEEN overhead.start and overhead.end)
    OR (cuda.start < overhead.start AND cuda.end > overhead.end)
);
```

Results:

```
COUNT(*)
----------
1095
```

**Find CUDA API Calls That Resulted in Original Graph Node Creation.**

```
SELECT graph.graphNodeId, api.start, graph.start as graphStart, api.end,
    api.globalTid, api.correlationId, api.globalTid,
    (SELECT value FROM StringIds where api.nameId == id) as name
FROM CUPTI_ACTIVITY_KIND_RUNTIME as api
JOIN
    (
        SELECT start, graphNodeId, globalTid from CUDA_GRAPH_NODE_EVENTS
        GROUP BY graphNodeId
        HAVING COUNT(originalGraphNodeId) = 0
    ) as graph
ON api.globalTid == graph.globalTid AND api.start < graph.start AND api.end > graph.start
ORDER BY graphNodeId;
```

Results:

```
graphNodeId  start       graphStart  end         globalTid        correlationId  globalTid        name
-----------  ----------  ----------  ----------  ---------------  -------------  ---------------  -----------------------------
1            584366518   584378040   584379102   281560221750233  109            281560221750233  cudaGraphAddMemcpyNode_v10000
2            584379402   584382428   584383139   281560221750233  110            281560221750233  cudaGraphAddMemsetNode_v10000
3            584390663   584395352   584396053   281560221750233  111            281560221750233  cudaGraphAddKernelNode_v10000
4            584396314   584397857   584398438   281560221750233  112            281560221750233  cudaGraphAddMemsetNode_v10000
5            584398759   584400311   584400812   281560221750233  113            281560221750233  cudaGraphAddKernelNode_v10000
6            584401083   584403047   584403527   281560221750233  114            281560221750233  cudaGraphAddMemcpyNode_v10000
7            584403928   584404920   584405491   281560221750233  115            281560221750233  cudaGraphAddHostNode_v10000
29           632107852   632117921   632121407   281560221750233  144            281560221750233  cudaMemcpyAsync_v3020
30           632122168   632125545   632127989   281560221750233  145            281560221750233  cudaMemsetAsync_v3020
31           632131546   632133339   632135584   281560221750233  147            281560221750233  cudaMemsetAsync_v3020
34           632162514   632167393   632169297   281560221750233  151            281560221750233  cudaMemcpyAsync_v3020
35           632170068   632173334   632175388   281560221750233  152            281560221750233  cudaLaunchHostFunc_v10000
```

**Backtraces for OSRT Ranges**

Adding text columns makes results of the query below more human-readable.

```
ALTER TABLE OSRT_API ADD COLUMN name TEXT;
UPDATE OSRT_API SET name = (SELECT value FROM StringIds WHERE OSRT_API.nameId = StringIds.id);

ALTER TABLE OSRT_CALLCHAINS ADD COLUMN symbolName TEXT;
UPDATE OSRT_CALLCHAINS SET symbolName = (SELECT value FROM StringIds WHERE symbol = StringIds.id);

ALTER TABLE OSRT_CALLCHAINS ADD COLUMN moduleName TEXT;
UPDATE OSRT_CALLCHAINS SET moduleName = (SELECT value FROM StringIds WHERE module = StringIds.id);
```

Print backtrace of the longest OSRT range

```
SELECT globalTid / 0x1000000 % 0x1000000 AS PID, globalTid % 0x1000000 AS TID,
    start, end, name, callchainId, stackDepth, symbolName, moduleName
FROM OSRT_API LEFT JOIN OSRT_CALLCHAINS ON callchainId == OSRT_CALLCHAINS.id
WHERE OSRT_API.rowid IN (SELECT rowid FROM OSRT_API ORDER BY end - start DESC LIMIT 1)
ORDER BY stackDepth LIMIT 10;
```

Results:

```
PID         TID         start       end         name                    callchainId  stackDepth  symbolName                      moduleName
----------  ----------  ----------  ----------  ----------------------  -----------  ----------  ------------------------------  ----------------------------------------
19163       19176       360897690   860966851   pthread_cond_timedwait  88           0           pthread_cond_timedwait@GLIBC_2  /lib/x86_64-linux-gnu/libpthread-2.27.so
19163       19176       360897690   860966851   pthread_cond_timedwait  88           1           0x7fbc983b7227                  /usr/lib/x86_64-linux-gnu/libcuda.so.418
19163       19176       360897690   860966851   pthread_cond_timedwait  88           2           0x7fbc9835d5c7                  /usr/lib/x86_64-linux-gnu/libcuda.so.418
19163       19176       360897690   860966851   pthread_cond_timedwait  88           3           0x7fbc983b64a8                  /usr/lib/x86_64-linux-gnu/libcuda.so.418
19163       19176       360897690   860966851   pthread_cond_timedwait  88           4           start_thread                    /lib/x86_64-linux-gnu/libpthread-2.27.so
19163       19176       360897690   860966851   pthread_cond_timedwait  88           5           __clone                         /lib/x86_64-linux-gnu/libc-2.27.so
```

Profiled processes output streams

```
ALTER TABLE ProcessStreams ADD COLUMN filename TEXT;
UPDATE ProcessStreams SET filename = (SELECT value FROM StringIds WHERE ProcessStreams.filenameId = StringIds.id);

ALTER TABLE ProcessStreams ADD COLUMN content TEXT;
UPDATE ProcessStreams SET content = (SELECT value FROM StringIds WHERE ProcessStreams.contentId = StringIds.id);
```

Select all collected stdout and stderr streams.

```
select globalPid / 0x1000000 % 0x1000000 AS PID, filename, content from ProcessStreams;
```

Results:

```
PID         filename                                                 content
----------  -------------------------------------------------------  --------------------------------------------------------------------------------------------------------------------
19163       /tmp/nvidia/nsight_systems/streams/pid_19163_stdout.log  /home/user_name/NVIDIA_CUDA-10.1_Samples/6_Advanced/radixSortThrust/radixSortThrust Starting...

GPU Device 0: "Quadro P2000" with compute capability 6.1

Sorting 1048576 32-bit unsigned int keys and values

radixSortThrust, Throughput = 401.0872 MElements/s, Time = 0.00261 s, Size = 1048576 elements
Test passed

19163       /tmp/nvidia/nsight_systems/streams/pid_19163_stderr.log
```

**Thread Summary**

Please note, that Nsight Systems applies additional logic during sampling events processing to work around lost events. This means that the results of the below query might differ slightly from the ones shown in “Analysis summary” tab.

Thread summary calculated using CPU cycles (when available).

```
SELECT
    globalTid / 0x1000000 % 0x1000000 AS PID,
    globalTid % 0x1000000 AS TID,
    ROUND(100.0 * SUM(cpuCycles) /
        (
            SELECT SUM(cpuCycles) FROM COMPOSITE_EVENTS
            GROUP BY globalTid / 0x1000000000000 % 0x100
        ),
        2
    ) as CPU_utilization,
    (SELECT value FROM StringIds WHERE id =
        (
            SELECT nameId FROM ThreadNames
            WHERE ThreadNames.globalTid = COMPOSITE_EVENTS.globalTid
        )
    ) as thread_name
FROM COMPOSITE_EVENTS
GROUP BY globalTid
ORDER BY CPU_utilization DESC
LIMIT 10;
```

Results:

```
PID         TID         CPU_utilization  thread_name
----------  ----------  ---------------  ---------------
19163       19163       98.4             radixSortThrust
19163       19168       1.35             CUPTI worker th
19163       19166       0.25             [NS]
```

Thread running time may be calculated using scheduling data, when PMU counter data was not collected.

```
CREATE INDEX sched_start ON SCHED_EVENTS (start);

CREATE TABLE CPU_USAGE AS
SELECT
    first.globalTid as globalTid,
    (SELECT nameId FROM ThreadNames WHERE ThreadNames.globalTid = first.globalTid) as nameId,
    sum(second.start - first.start) as total_duration,
    count() as ranges_count
FROM SCHED_EVENTS as first
LEFT JOIN SCHED_EVENTS as second
ON second.rowid =
    (
        SELECT rowid
        FROM SCHED_EVENTS
        WHERE start > first.start AND globalTid = first.globalTid
        ORDER BY start ASC
        LIMIT 1
    )
WHERE first.isSchedIn != 0
GROUP BY first.globalTid
ORDER BY total_duration DESC;

SELECT
    globalTid / 0x1000000 % 0x1000000 AS PID,
    globalTid % 0x1000000 AS TID,
    (SELECT value FROM StringIds where nameId == id) as thread_name,
    ROUND(100.0 * total_duration / (SELECT SUM(total_duration) FROM CPU_USAGE), 2) as CPU_utilization
FROM CPU_USAGE
ORDER BY CPU_utilization DESC;
```

Results:

```
PID         TID         thread_name      CPU_utilization
----------  ----------  ---------------  ---------------
19163       19163       radixSortThrust  93.74
19163       19169       radixSortThrust  3.22
19163       19168       CUPTI worker th  2.46
19163       19166       [NS]             0.44
19163       19172       radixSortThrust  0.07
19163       19167       [NS Comms]       0.05
19163       19176       radixSortThrust  0.02
19163       19170       radixSortThrust  0.0
```

**Function Table**

These examples demonstrate how to calculate Flat and BottomUp (for top level only) views statistics.

To set up:

```
ALTER TABLE SAMPLING_CALLCHAINS ADD COLUMN symbolName TEXT;
UPDATE SAMPLING_CALLCHAINS SET symbolName = (SELECT value FROM StringIds WHERE symbol = StringIds.id);

ALTER TABLE SAMPLING_CALLCHAINS ADD COLUMN moduleName TEXT;
UPDATE SAMPLING_CALLCHAINS SET moduleName = (SELECT value FROM StringIds WHERE module = StringIds.id);
```

To get flat view:

```
SELECT symbolName, moduleName, ROUND(100.0 * sum(cpuCycles) /
    (SELECT SUM(cpuCycles) FROM COMPOSITE_EVENTS), 2) AS flatTimePercentage
FROM SAMPLING_CALLCHAINS
LEFT JOIN COMPOSITE_EVENTS ON SAMPLING_CALLCHAINS.id == COMPOSITE_EVENTS.id
GROUP BY symbol, module
ORDER BY flatTimePercentage DESC
LIMIT 5;
```

To get BottomUp view (top level only):

```
SELECT symbolName, moduleName, ROUND(100.0 * sum(cpuCycles) /
    (SELECT SUM(cpuCycles) FROM COMPOSITE_EVENTS), 2) AS selfTimePercentage
FROM SAMPLING_CALLCHAINS
LEFT JOIN COMPOSITE_EVENTS ON SAMPLING_CALLCHAINS.id == COMPOSITE_EVENTS.id
WHERE stackDepth == 0
GROUP BY symbol, module
ORDER BY selfTimePercentage DESC
LIMIT 5;
```

Results:

```
symbolName   moduleName   flatTimePercentage
-----------  -----------  ------------------
[Max depth]  [Max depth]  99.92
thrust::zip  /home/user_  24.17
thrust::zip  /home/user_  24.17
thrust::det  /home/user_  24.17
thrust::det  /home/user_  24.17
symbolName      moduleName                                   selfTimePercentage
--------------  -------------------------------------------  ------------------
0x7fbc984982b6  /usr/lib/x86_64-linux-gnu/libcuda.so.418.39  5.29
0x7fbc982d0010  /usr/lib/x86_64-linux-gnu/libcuda.so.418.39  2.81
thrust::iterat  /home/user_name/NVIDIA_CUDA-10.1_Samples/6_  2.23
thrust::iterat  /home/user_name/NVIDIA_CUDA-10.1_Samples/6_  1.55
void thrust::i  /home/user_name/NVIDIA_CUDA-10.1_Samples/6_  1.55
```

**DX12 API Frame Duration Histogram**

The example demonstrates how to calculate DX12 CPU frames durartion and construct a histogram out of it.

```
CREATE INDEX DX12_API_ENDTS ON DX12_API (end);

CREATE TEMP VIEW DX12_API_FPS AS SELECT end AS start,
    (SELECT end FROM DX12_API
        WHERE end > outer.end AND nameId == (SELECT id FROM StringIds
            WHERE value == "IDXGISwapChain::Present")
        ORDER BY end ASC LIMIT 1) AS end
FROM DX12_API AS outer
    WHERE nameId == (SELECT id FROM StringIds WHERE value == "IDXGISwapChain::Present")
ORDER BY end;
```

Number of frames with a duration of [X, X + 1) milliseconds.

```
SELECT
    CAST((end - start) / 1000000.0 AS INT) AS duration_ms,
    count(*)
FROM DX12_API_FPS
WHERE end IS NOT NULL
GROUP BY duration_ms
ORDER BY duration_ms;
```

Results:

```
duration_ms  count(*)
-----------  ----------
3            1
4            2
5            7
6            153
7            19
8            116
9            16
10           8
11           2
12           2
13           1
14           4
16           3
17           2
18           1
```

**GPU Context Switch Events Enumeration**

GPU context duration is between first BEGIN and a matching END event.

```
SELECT (CASE tag WHEN 8 THEN "BEGIN" WHEN 7 THEN "END" END) AS tag,
    globalPid / 0x1000000 % 0x1000000 AS PID,
    vmId, seqNo, contextId, timestamp, gpuId FROM GPU_CONTEXT_SWITCH_EVENTS
WHERE tag in (7, 8) ORDER BY seqNo LIMIT 10;
```

Results:

```
tag         PID         vmId        seqNo       contextId   timestamp   gpuId
----------  ----------  ----------  ----------  ----------  ----------  ----------
BEGIN       23371       0           0           1048578     56759171    0
BEGIN       23371       0           1           1048578     56927765    0
BEGIN       23371       0           3           1048578     63799379    0
END         23371       0           4           1048578     63918806    0
BEGIN       19397       0           5           1048577     64014692    0
BEGIN       19397       0           6           1048577     64250369    0
BEGIN       19397       0           8           1048577     1918310004  0
END         19397       0           9           1048577     1918521098  0
BEGIN       19397       0           10          1048577     2024164744  0
BEGIN       19397       0           11          1048577     2024358650  0
```

**Resolve NVTX Category Name**

The example demonstrates how to resolve NVTX category name for NVTX marks and ranges.

```
WITH
  event AS (
    SELECT *
    FROM NVTX_EVENTS
    WHERE eventType IN (34, 59, 60) -- mark, push/pop, start/end
  ),
  category AS (
    SELECT
      category,
      domainId,
      text AS categoryName
    FROM NVTX_EVENTS
    WHERE eventType == 33 --  new category
  )
SELECT
  start,
  end,
  globalTid,
  eventType,
  domainId,
  category,
  categoryName,
  text
FROM event JOIN category USING (category, domainId)
ORDER BY start;
```

Results:

```
start       end         globalTid        eventType   domainId    category    categoryName               text
----------  ----------  ---------------  ----------  ----------  ----------  -------------------------  ----------------
18281150    18311960    281534938484214  59          0           1           FirstCategoryUnderDefault  Push Pop Range A
18288187    18306674    281534938484214  59          0           2           SecondCategoryUnderDefaul  Push Pop Range B
18294247                281534938484214  34          0           1           FirstCategoryUnderDefault  Mark A
18300034                281534938484214  34          0           2           SecondCategoryUnderDefaul  Mark B
18345546    18372595    281534938484214  60          1           1           FirstCategoryUnderMyDomai  Start End Range
18352924    18378342    281534938484214  60          1           2           SecondCategoryUnderMyDoma  Start End Range
18359634                281534938484214  34          1           1           FirstCategoryUnderMyDomai  Mark A
18365448                281534938484214  34          1           2           SecondCategoryUnderMyDoma  Mark B
```

**Rename CUDA Kernels with NVTX**

The example demonstrates how to map innermost NVTX push-pop range to a matching CUDA kernel run.

```
ALTER TABLE CUPTI_ACTIVITY_KIND_KERNEL ADD COLUMN nvtxRange TEXT;
CREATE INDEX nvtx_start ON NVTX_EVENTS (start);

UPDATE CUPTI_ACTIVITY_KIND_KERNEL SET nvtxRange = (
    SELECT NVTX_EVENTS.text
    FROM NVTX_EVENTS JOIN CUPTI_ACTIVITY_KIND_RUNTIME ON
        NVTX_EVENTS.eventType == 59 AND
        NVTX_EVENTS.globalTid == CUPTI_ACTIVITY_KIND_RUNTIME.globalTid AND
        NVTX_EVENTS.start <= CUPTI_ACTIVITY_KIND_RUNTIME.start AND
        NVTX_EVENTS.end >= CUPTI_ACTIVITY_KIND_RUNTIME.end
    WHERE
        CUPTI_ACTIVITY_KIND_KERNEL.correlationId == CUPTI_ACTIVITY_KIND_RUNTIME.correlationId
    ORDER BY NVTX_EVENTS.start DESC LIMIT 1
);

SELECT start, end, globalPid, StringIds.value as shortName, nvtxRange
FROM CUPTI_ACTIVITY_KIND_KERNEL JOIN StringIds ON shortName == id
ORDER BY start LIMIT 6;
```

Results:

```
start       end         globalPid          shortName      nvtxRange
----------  ----------  -----------------  -------------  ----------
526545376   526676256   72057700439031808  MatrixMulCUDA
526899648   527030368   72057700439031808  MatrixMulCUDA  Add
527031648   527162272   72057700439031808  MatrixMulCUDA  Add
527163584   527294176   72057700439031808  MatrixMulCUDA  My Kernel
527296160   527426592   72057700439031808  MatrixMulCUDA  My Range
527428096   527558656   72057700439031808  MatrixMulCUDA
```

**Select CUDA Calls With Backtraces**

```
ALTER TABLE CUPTI_ACTIVITY_KIND_RUNTIME ADD COLUMN name TEXT;
UPDATE CUPTI_ACTIVITY_KIND_RUNTIME SET name = (SELECT value FROM StringIds WHERE CUPTI_ACTIVITY_KIND_RUNTIME.nameId = StringIds.id);

ALTER TABLE CUDA_CALLCHAINS ADD COLUMN symbolName TEXT;
UPDATE CUDA_CALLCHAINS SET symbolName = (SELECT value FROM StringIds WHERE symbol = StringIds.id);

SELECT globalTid % 0x1000000 AS TID,
    start, end, name, callchainId, stackDepth, symbolName
FROM CUDA_CALLCHAINS JOIN CUPTI_ACTIVITY_KIND_RUNTIME ON callchainId == CUDA_CALLCHAINS.id
ORDER BY callchainId, stackDepth LIMIT 11;
```

Results:

```
TID         start       end         name           callchainId  stackDepth  symbolName
----------  ----------  ----------  -------------  -----------  ----------  --------------
11928       168976467   169077826   cuMemAlloc_v2  1            0           0x7f13c44f02ab
11928       168976467   169077826   cuMemAlloc_v2  1            1           0x7f13c44f0b8f
11928       168976467   169077826   cuMemAlloc_v2  1            2           0x7f13c44f3719
11928       168976467   169077826   cuMemAlloc_v2  1            3           cuMemAlloc_v2
11928       168976467   169077826   cuMemAlloc_v2  1            4           cudart::driver
11928       168976467   169077826   cuMemAlloc_v2  1            5           cudart::cudaAp
11928       168976467   169077826   cuMemAlloc_v2  1            6           cudaMalloc
11928       168976467   169077826   cuMemAlloc_v2  1            7           cudaError cuda
11928       168976467   169077826   cuMemAlloc_v2  1            8           main
11928       168976467   169077826   cuMemAlloc_v2  1            9           __libc_start_m
11928       168976467   169077826   cuMemAlloc_v2  1            10          _start
```

**SLI Peer-to-Peer Query**

The example demonstrates how to query SLI Peer-to-Peer events with resource size greater than value and within a time range sorted by resource size descending.

```
SELECT *
FROM SLI_P2P
WHERE resourceSize < 98304 AND start > 1568063100 AND end < 1579468901
ORDER BY resourceSize DESC;
```

Results:

```
start       end         eventClass  globalTid          gpu         frameId     transferSkipped  srcGpu      dstGpu      numSubResources  resourceSize  subResourceIdx  smplWidth   smplHeight  smplDepth   bytesPerElement  dxgiFormat  logSurfaceNames  transferInfo  isEarlyPushManagedByNvApi  useAsyncP2pForResolve  transferFuncName  regimeName  debugName   bindType
----------  ----------  ----------  -----------------  ----------  ----------  ---------------  ----------  ----------  ---------------  ------------  --------------  ----------  ----------  ----------  ---------------  ----------  ---------------  ------------  -------------------------  ---------------------  ----------------  ----------  ----------  ----------
1570351100  1570351101  62          72057698056667136  0           771         0                256         512         1                1048576       0               256         256         1           16               2                            3             0                          0
1570379300  1570379301  62          72057698056667136  0           771         0                256         512         1                1048576       0               64          64          64          4                31                           3             0                          0
1572316400  1572316401  62          72057698056667136  0           773         0                256         512         1                1048576       0               256         256         1           16               2                            3             0                          0
1572345400  1572345401  62          72057698056667136  0           773         0                256         512         1                1048576       0               64          64          64          4                31                           3             0                          0
1574734300  1574734301  62          72057698056667136  0           775         0                256         512         1                1048576       0               256         256         1           16               2                            3             0                          0
1574767200  1574767201  62          72057698056667136  0           775         0                256         512         1                1048576       0               64          64          64          4                31                           3             0                          0
```

**Generic Events**

Syscall usage histogram by PID:

```
SELECT json_extract(data, '$.common_pid') AS PID, count(*) AS total
FROM GENERIC_EVENTS WHERE PID IS NOT NULL AND typeId = (
  SELECT typeId FROM GENERIC_EVENT_TYPES
  WHERE json_extract(data, '$.Name') = "raw_syscalls:sys_enter")
GROUP BY PID
ORDER BY total DESC
LIMIT 10;
```

Results:

```
PID         total
----------  ----------
5551        32811
9680        3988
4328        1477
9564        1246
4376        1204
4377        1167
4357        656
4355        655
4356        640
4354        633
```

**Fetching Generic Events in JSON Format**

Text and JSON export modes don’t include generic events. Use the below queries (without LIMIT clause) to extract JSON lines representation of generic events, types and sources.

```
SELECT json_insert('{}',
    '$.sourceId', sourceId,
    '$.data', json(data)
)
FROM GENERIC_EVENT_SOURCES LIMIT 2;

SELECT json_insert('{}',
    '$.typeId', typeId,
    '$.sourceId', sourceId,
    '$.data', json(data)
)
FROM GENERIC_EVENT_TYPES LIMIT 2;

SELECT json_insert('{}',
    '$.rawTimestamp', rawTimestamp,
    '$.timestamp', timestamp,
    '$.typeId', typeId,
    '$.data', json(data)
)
FROM GENERIC_EVENTS LIMIT 2;
```

Results:

```
json_insert('{}',
    '$.sourceId', sourceId,
    '$.data', json(data)
)
---------------------------------------------------------------------------------------------------------------
{"sourceId":72057602627862528,"data":{"Name":"FTrace","TimeSource":"ClockMonotonicRaw","SourceGroup":"FTrace"}}
json_insert('{}',
    '$.typeId', typeId,
    '$.sourceId', sourceId,
    '$.data', json(data)
)
--------------------------------------------------------------------------------------------------------------------
{"typeId":72057602627862547,"sourceId":72057602627862528,"data":{"Name":"raw_syscalls:sys_enter","Format":"\"NR %ld (%lx, %lx, %lx, %lx, %lx, %lx)\", REC->id, REC->args[0], REC->args[1], REC->args[2], REC->args[3], REC->args[4], REC->args[5]","Fields":[{"Name":"common_pid","Prefix":"int","Suffix":""},{"Name":"id","Prefix":"long","S
{"typeId":72057602627862670,"sourceId":72057602627862528,"data":{"Name":"irq:irq_handler_entry","Format":"\"irq=%d name=%s\", REC->irq, __get_str(name)","Fields":[{"Name":"common_pid","Prefix":"int","Suffix":""},{"Name":"irq","Prefix":"int","Suffix":""},{"Name":"name","Prefix":"__data_loc char[]","Suffix":""},{"Name":"common_type",
json_insert('{}',
    '$.rawTimestamp', rawTimestamp,
    '$.timestamp', timestamp,
    '$.typeId', typeId,
    '$.data', json(data)
)
--------------------------------------------------------------------------------------------------------------------
{"rawTimestamp":1183694330725221,"timestamp":6236683,"typeId":72057602627862670,"data":{"common_pid":"0","irq":"66","name":"327696","common_type":"142","common_flags":"9","common_preempt_count":"0"}}
{"rawTimestamp":1183694333695687,"timestamp":9207149,"typeId":72057602627862670,"data":{"common_pid":"0","irq":"66","name":"327696","common_type":"142","common_flags":"9","common_preempt_count":"0"}}
```

<a id="arrow-format-description"></a>
### Arrow Format Description

The Arrow type exported file uses the IPC stream format to store the data in a file. The tables can be read by opening the file as an arrow stream. For example one can use the `open_stream` function from the arrow python package. For more information on the interfaces that can be used to read an IPC stream file, please refer to the Apache Arrow documentation [[1](https://arrow.apache.org/docs/python/api/ipc.html), [2](https://arrow.apache.org/docs/python/ipc.html)].

The name of each table is included in the schema metadata. Thus, while reading each table, the user can extract the table title from the metadata. The table name metadata field has the key `table_name`. The titles of all the available tables can be found in section [SQLite Schema Reference](#sqlite-schema-reference).

<a id="json-and-text-format-description"></a>
### JSON and Text Format Description

JSON and TXT export formats are generated by serializing buffered messages, each on a new line. First, all collected events are processed. Then strings are serialized, followed by stdout, stderr streams if any, followed by thread names.

Output layout:

```
{Event #1}
{Event #2}
...
{Event #N}
{Strings}
{Streams}
{Threads}
```

For easier grepping of JSON output, the `--separate-strings` switch may be used to force manual splitting of strings, streams and thread names data.

Example line split: `nsys export --export-json --separate-strings sample.nsys-rep -- -`

```
{"type":"String","id":"3720","value":"Process 14944 was launched by the profiler"}
{"type":"String","id":"3721","value":"Profiling has started."}
{"type":"String","id":"3722","value":"Profiler attached to the process."}
{"type":"String","id":"3723","value":"Profiling has stopped."}
{"type":"ThreadName","globalTid":"72057844756653436","nameId":"14","priority":"10"}
{"type":"ThreadName","globalTid":"72057844756657940","nameId":"15","priority":"10"}
{"type":"ThreadName","globalTid":"72057844756654400","nameId":"24","priority":"10"}
```

Compare with: `nsys export --export-json sample.nsys-rep -- -`

```
{"data":["[Unknown]","[Unknown kernel module]","[Max depth]","[Broken backtraces]",
  "[Called from Java]","QnxKernelTrace","mm_","task_submit","class_id","syncpt_id",
  "syncpt_thresh","pid","tid","FTrace","[NSys]","[NSys Comms]", "..." ,"Process
  14944 was launched by the profiler","Profiling has started.","Profiler attached
  to the process.","Profiling has stopped."]}
{"data":[{"nameIdx":"14","priority":"10","globalTid":"72057844756653436"},
  {"nameIdx":"15","priority":"10","globalTid":"72057844756657940"},{"nameIdx":"24",
  "priority":"10","globalTid":"72057844756654400"}]}
```

Note, that only last few lines are shown here for clarity and that carriage returns and indents were added to avoid wrapping documentation.

<a id="statistical-analysis"></a>
## Statistical Analysis

<a id="statistical-reports-shipped-with-product-name"></a>
### Statistical Reports Shipped With Nsight Systems

The Nsight Systems development team created and maintains a set of report scripts for some of the commonly requested statistical reports. These scripts will be updated to adapt to any changes in SQLite schema or internal data structures.

These scripts are located in the Nsight Systems package in the Target-<architecture>/reports directory. The following standard reports are available:

**Note:** The ability to display mangled names is a recent addition to the report file format, and requires that the profile data be captured with a recent version of Nsys. Re-exporting an existing report file is not sufficient. If the raw, mangled kernel name data is not available, the default demangled names will be used.

**Note:** All time values given in nanoseconds by default. If you wish to output the results using a different time unit, use the `--timeunit` option when running the recipe.

<a id="report-formatters-shipped-with-product-name"></a>
### Report Formatters Shipped With Nsight Systems

The following formats are available in Nsight Systems

<a id="expert-systems-analysis"></a>
## Expert Systems Analysis

The Nsight Systems expert system is a feature aimed at automatic detection of performance optimization opportunities in an application’s profile. It uses a set of predefined rules to determine if the application has known bad patterns.

<a id="using-expert-system-from-the-cli"></a>
### Using Expert System from the CLI

usage:

```
nsys [global-options] analyze [options]
       [nsys-rep-or-sqlite-file]
```

If a .nsys-rep file is given as the input file and there is no .sqlite file with the same name in the same directory, it will be generated.

**Note:** The Expert System view in the GUI will give you the equivalent command line.

<a id="using-expert-system-from-the-gui"></a>
### Using Expert System from the GUI

The Expert System View can be found in the same drop-down as the Events View. If there is no .sqlite file with the same name as the .nsys-rep file in the same directory, it will be generated.

The Expert System View has the following components:

1. Drop-down to select the rule to be run
2. Rule description and advice summary
3. CLI command that will give the same result
4. Table containing results of running the rule
5. Settings button that allows users to specify the rule’s arguments

![Expert systems information as shown in the GUI](https://archive.docs.nvidia.com/nsight-systems/2024.3/_images/expert-systems-gui.png)

A context menu is available to correlate the table entry with the timeline. The options are the same as the Events View:

* Zoom to Selected on Timeline (ctrl+double-click)

The highlighting is not supported for rules that do not return an event but rather an arbitrary time range (e.g. GPU utilization rules).

The CLI and GUI share the same rule scripts and messages. There might be some formatting differences between the output table in GUI and CLI.

<a id="expert-system-rules"></a>
### Expert System Rules

Rules are scripts that run on the SQLite DB output from Nsight Systems to find common improvable usage patterns.

Each rule has an advice summary with explanation of the problem found and suggestions to address it. Only the top 50 results are displayed by default.

There are currently six rules in the expert system. They are described below. Additional rules will be made available in a future version of Nsight Systems.

<a id="multi-report-analysis"></a>
## Multi-Report Analysis

Nsight Systems Multi-Report Analysis is functionality to better support complex
statistical analysis across multiple result files. Possible use cases for this
functionality include:

* Multi-Node Analysis - When you run Nsight Systems across a cluster, it
  typically generates one result file per rank on the cluster. While you can
  load multiple result files into the GUI for visualization, this analysis
  system allows you to run statistical analysis across all of the result files.
* Multi-Pass Analysis - Some features in Nsight Systems cannot be run together
  due to overhead or hardware considerations. For example, there are frequently
  more CPU performance counters available than your CPU has registers. Using
  this analysis, you could run multiple runs with different sets of counters
  and then analyze the results together.
* Multi-Run Analysis - Sometimes you want to compare two runs that were not
  taken at the same time together. Perhaps you ran the tool on two different
  hardware configurations and want to see what changed. Perhaps you are doing
  regression testing or performance improvement analysis and want to check your
  status. Comparing those result files statistically can show patterns.

**Analysis Steps**

Note

Prior to using multi-report analysis, please make sure that you have
installed all required dependencies. See **Installing Multi-Report Analysis
System** in the **Installation Guide** for more information.

1. Generate the reports - Generate the reports as you always have, in fact, you
   can use reports that you have generated previously.
2. Set up - Choose the recipe (See Available Recipes, below), give it any
   required parameters, and run.
3. Launch Analysis - Nsight Systems will run the analysis, using your local
   system or Dask, as you have selected.
4. Output - the output is a directory containing an .nsys-analysis file, which
   can then be opened within the Nsight Systems GUI.
5. View the data - depending on your recipe, you can have any number of
   visualizations, from simple tabular information to Jupyter notebooks which
   can be opened inside the GUI.

<a id="available-multi-report-recipes"></a>
### Available Multi-Report Recipes

All multi-report recipes are run using the `recipe` CLI command switch.

usage:

```
nsys recipe [args] <recipe-name> [recipe args]
```

Nsight Systems provides several initial analysis recipes, mostly based around
making our existing statistics and expert systems rules run multi-report.

These recipes can be found at
`<target-linux-x64>/python/packages/nsys-recipe/recipes`.
Please note that all recipes are in the form of python scripts. You may alter
the given recipes or write your own to meet your needs. Refer to
**Tutorial: Create a User-Defined Recipe** for an example of how to do this.
However, be advised that the APIs may change for the next few versions. Additional
recipes will be added on an ongoing basis.

For more information about a specific recipe, including recipe parameters,
please use `nsys recipe [recipe name] --help`.

* cuda\_api\_sum – CUDA API Summary
  :   This recipe provides a summary of CUDA API functions and their execution
      times.
* cuda\_api\_sync – CUDA Synchronization APIs
  :   This recipe identifies synchronization APIs that block the host until
      the issued CUDA calls are complete.
* cuda\_gpu\_kern\_pace – CUDA GPU Kernel Pacing
  :   This recipe investigates the progress and consistency of a particular
      CUDA kernel throughout the application.
* cuda\_gpu\_kern\_sum – CUDA GPU Kernel Summary
  :   This recipe provides a summary of CUDA kernels and their execution times.
* cuda\_gpu\_mem\_size\_sum – CUDA GPU MemOps Summary (by Size)
  :   This recipe provides a summary of GPU memory operations and the amount
      of memory they utilize.
* cuda\_gpu\_mem\_time\_sum – CUDA GPU MemOps Summary (by Time)
  :   This recipe provides a summary of GPU memory operations and their
      execution times.
* cuda\_gpu\_time\_util\_map – CUDA GPU Time Utilization Heatmap
  :   This recipe calculates the percentage of GPU utilization of CUDA kernels.
* cuda\_memcpy\_async – CUDA Async Memcpy with Pageable Memory
  :   This recipe identifies asynchronous memory transfers that end up
      becoming synchronous if the memory is pageable.
* cuda\_memcpy\_sync – CUDA Synchronous Memcpy
  :   This recipe identifies memory transfers that are synchronous.
* cuda\_memset\_sync – CUDA Synchronous Memset
  :   This recipe identifies synchronous memset operations with pinned host
      memory or Unified Memory region.
* diff – Statistics Diff
  :   This script compares outputs from two runs of the same statistical recipe.
* dx12\_mem\_ops – DX12 Memory Operations
  :   This recipe flags problematic memory operations with warnings.
* gpu\_gaps – GPU Gaps
  :   This recipe identifies time regions where a GPU is idle for longer than
      a set threshold.
* gpu\_metric\_util\_map – GPU Metric Utilization Heatmap
  :   This recipe calculates the percentage of SM Active, SM Issue, and
      Tensor Active metrics.
* gpu\_time\_util – GPU Time Utilization
  :   This recipe identifies time regions with low GPU utilization.
* mpi\_gpu\_time\_util\_map – MPI and GPU Time Utilization Heatmap
  :   This recipe calculates the percentage of GPU and MPI utilization and the
      overlap between the two.
* mpi\_sum – MPI Summary
  :   This recipe provides a summary of MPI functions and their execution times.
* nccl\_gpu\_overlap\_trace – NCCL GPU Overlap Trace
  :   This recipe calculates the percentage of overlap for communication and
      compute kernels.
* nccl\_gpu\_proj\_sum – NCCL GPU Projection Summary
  :   This recipe provides a summary of NCCL functions projected from the CPU
      onto the GPU, and their execution times.
* nccl\_gpu\_time\_util\_map – NCCL GPU Time Utilization Heatmap
  :   This recipe calculates the GPU utilization percentage of NCCL and
      compute kernels, as well as the overlap between the two.
* nccl\_sum – NCCL Summary
  :   This recipe provides a summary of NCCL functions and their execution
      times.
* network\_traffic\_map – Network Devices Traffic Heatmap
  :   This recipe displays heatmaps of sent traffic, received traffic, and
      congestion events for network devices.
* nvtx\_gpu\_proj\_pace – NVTX GPU Projection Pacing
  :   This recipe investigates the progress and consistency of a particular
      NVTX range projected from the CPU onto the GPU, throughout the
      application.
* nvtx\_gpu\_proj\_sum – NVTX GPU Projection Summary
  :   This recipe provides a summary of NVTX time ranges projected from the
      CPU onto the GPU, and their execution times.
* nvtx\_gpu\_proj\_trace – NVTX GPU Projection Trace
  :   This recipe provides a trace of NVTX time ranges projected from the CPU
      onto the GPU.
* nvtx\_pace – NVTX Pacing
  :   This recipe investigates the progress and consistency of a particular
      NVTX range throughout the application.
* nvtx\_sum – NVTX Range Summary
  :   This recipe provides a summary of NVTX Start/End and Push/Pop Ranges,
      and their execution times.
* osrt\_sum – OS Runtime Summary
  :   This recipe provides a summary of C library functions and their
      execution times.
* ucx\_gpu\_time\_util\_map – UCX and GPU Time Utilization Heatmap
  :   This recipe calculates the percentage of GPU and UCX utilization and the
      overlap between the two.

<a id="opening-in-jupyter-notebook"></a>
### Opening in Jupyter Notebook

Running the recipe command creates a new analysis file (.nsys-analysis). Open the Nsight Systems GUI and select `File->Open`, and pick your file.

![Analysis in Nsys GUI](https://archive.docs.nvidia.com/nsight-systems/2024.3/_images/recipe-jupyter1.png)

Open the folder icon and click on the notebook icon to open the Jupyter notebook.

![Select .nsys-analysis file](https://archive.docs.nvidia.com/nsight-systems/2024.3/_images/recipe-jupyter2.png)

Run the Jupyter notebook:

![Run notebook](https://archive.docs.nvidia.com/nsight-systems/2024.3/_images/recipe-jupyter3.png)

And the output appears on-screen. In this case a heat map of activity running a Jacobi solver.

![Heatmap](https://archive.docs.nvidia.com/nsight-systems/2024.3/_images/recipe-jupyter4.png)

<a id="configuring-dask"></a>
### Configuring Dask

The multi-report analysis system does not offer options to configure the Dask environment. However, you could achieve this by modifying the recipe script directly or using one of the following from Dask’s configuration system:

* YAML files: Dask by default searches for all YAML files in `~/.config/dask/` or `/etc/dask/`. This search path can be changed using the environment variable `DASK_ROOT_CONFIG` or `DASK_CONFIG`. See Dask documentation for the complete list of locations and the lookup order. Example:

  ```
  $ cat example.yaml
  'Distributed':
          'scheduler':
              'allowed-failures': 5
  ```
* Environment variables: Dask searches for all environment variables that start with `DASK_`, then transforms keys by converting to lower-case and changing double-underscores to nested structures. See Dask documentation for the complete list of variables. Example:

  ```
  DASK_DISTRIBUTED__SCHEDULER__ALLOWED_FAILURES=5
  ```

**Dask Client**

With no configuration set, the dask-futures mode option initializes the Dask Client with the default arguments, which results in creating a LocalCluster in the background. The following are the YAML/environment variables that could be set to change the default behavior:

* distributed.comm.timeouts.connect / DASK\_DISTRIBUTED\_\_COMM\_\_TIMEOUTS\_\_CONNECT
* client-name / DASK\_CLIENT\_NAME
* scheduler-address / DASK\_SCHEDULER\_ADDRESS
* distributed.client.heartbeat / DASK\_DISTRIBUTED\_\_CLIENT\_\_HEARTBEAT
* distributed.client.scheduler-info-interval / DASK\_DISTRIBUTED\_\_CLIENT\_\_SCHEDULER\_INFO\_INTERVAL
* distributed.client.preload / DASK\_DISTRIBUTED\_\_CLIENT\_\_PRELOAD
* distributed.client.preload-argv / DASK\_DISTRIBUTED\_\_CLIENT\_\_PRELOAD\_ARGV

**Recipe’s environment variables**

Recipe has its own list of environment variables to make the configuration more complete and flexible. These environment variables are either missing from Dask’s configuration system or specific to the recipe system:

* NSYS\_DASK\_SCHEDULER\_FILE: Path to a file with scheduler information. It will be used to initialize the Dask Client.
* NSYS\_DIR: Path to the directory of Nsight Systems containing the target and host directories. The nsys executable and the recipe dependencies will be searched in this directory instead of the one deduced from the currently running recipe file path.

<a id="tutorial-create-a-user-defined-recipe"></a>
### Tutorial: Create a User-Defined Recipe

The Nsight Systems recipe system is designed to be extensible and we hope that
many users will use it to create their own recipes. This short tutorial will
highlight the steps needed to create a recipe that is a customized version of
one of the recipes that is included in the Nsight Systems recipe package.

**Step 1: Create the recipe directory and script**

Make a new directory in the
`<install-dir>/target-linux-x64/python/packages/nsys_recipe/recipes` folder based on
the name of your new recipe. For this example, we will call our new recipe
new\_metric\_util\_map. We will copy the existing gpu\_metric\_util\_map.py script
and create a new script called
new\_metric\_util\_map.py in the new\_metric\_util\_map directory. We will also
copy the heatmap.ipynb and metadata json files into the new\_metric\_util\_map
directory. Type these steps in a Linux terminal window:

```
> cd <install-dir>/target-linux-x64/python/packages/nsys_recipe
> mkdir new_metric_util_map
> cp gpu_metric_util_map/metadata.json new_metric_util_map/metadata.json
> cp gpu_metric_util_map/heatmap.ipynb new_metric_util_map/heatmap.ipynb
> cp gpu_metric_util_map/gpu_metric_util_map.py new_metric_util_map/new_metric_util_map.py
```

Replace the module name in metadata.json with new\_metric\_util\_map
and update the display name and description to your preference. Also, rename
the class name GpuMetricUtilMap in new\_metric\_util\_map.py to
NewMetricUtilMap. We will discuss the detailed functionality of the new
recipe code in the subsequent steps.

**Step 2: Modify the mapper function**

Many recipes are structured as a map-reduce algorithm. The mapper function is
called for every .nsys-rep file in the report directory. The mapper function
performs a series of calculations on the events in each Nsight Systems report
and produces an intermediate data set. The intermediate results are then
combined by the reduce function to produce the final results. The mapper
function can be called in parallel, either on multiple cores of a single node
(using the concurrent python module), or multiple ranks of a multi-node recipe
analysis (using the Dask distributed module).

When we create a new recipe, we need to create a class that derives from the
Recipe base class. For our example, that class will be called NewMetricUtilMap
(which we had renamed in step 1).

The mapper function is called mapper\_func(). It will first convert the .nsys-rep
file into a data storage file (SQLite/Parquet/Arrow), if the file does
not already exist. It then reads all the necessary tables from the exported file
into Pandas Dataframes needed by the recipe. GPU Metric data is stored using a
database schema table called GENERIC\_EVENTS. For extra flexibility,
GENERIC\_EVENTS represents the data as a JSON object, which is stored as a string.
The NewMetricUtilMap class extracts fields from the JSON object and accumulates
them over the histogram bins of the heat map.

The original script retrieved three GPU metrics: SM Active, SM Issue, and Tensor
Active. In our new version of the script, we will extract a fourth metric,
Unallocated Warps in Active SMs.

1. Find this line (approximately line 75):

   ```
   metric_cols = [
       "SMs Active" if "SMs Active" in df else "SM Active",
       "SM Issue",
       "Tensor Active",
   ]
   ```
2. Add the Unallocated Warps in Active SMs metric:

   ```
   metric_cols = [
       "SMs Active" if "SMs Active" in df else "SM Active",
       "SM Issue",
       "Tensor Active",
       "Unallocated Warps in Active SMs",
   ]
   ```

**Step 3: Modify the reduce function**

Our new mapper function will extract four GPU metrics and return them as a
Pandas DataFrame. The reduce function receives a list of DataFrames, one for
each .nsys-rep file in the analysis, and combines them into a single DataFrame
using the Pandas concat function. Since the reducer function is generic in our
case, no modifications are needed. However, if you would like to add any
additional post-processing, you can do so in this function.

**Step 4: Add a plot to the Jupyter notebook**

Our new recipe class will create a Parquet output file with all the data
produced by the reducer function, using the to\_parquet() function. It will also
create a Jupyter notebook file using the create\_notebook() function.

In this step, we will change the create\_notebook() function to produce a plot
for our fourth metric. To do this, we need to change these two lines (located
in the second cell of new\_metric\_util\_map/heatmap.ipynb):

```
metrics = [
   "SMs Active" if "SMs Active" in df else "SM Active",
   "SM Issue",
   "Tensor Active",
]
```

To this:

```
metrics = [
    "SMs Active" if "SMs Active" in df else "SM Active",
    "SM Issue",
    "Tensor Active",
    "Unallocated Warps in Active SMs",
]
```

That completes all the modifications for our NewMetricUtilMap class.

**Step 5: Run the new recipe**

If the new recipe is located in the default recipe directory nsys\_recipe/recipes,
we can directly run it using the `nsys recipe` command like this:

```
> nsys recipe new_metric_util_map --input <directory of reports>
```

It is also possible to have a recipe located outside of this directory. In this
case, you need to set the environment variable NSYS\_RECIPE\_PATH to the directory
containing the recipe when running the `nsys recipe` command.

When successful, the recipe should produce a new recipe result directory called
new\_metric\_util\_map-1.

If we open the Jupyter notebook in that recipe and execute the code, we should
see our new heatmap along with the three plots produced by the original version
of the recipe. Here is an example:

![Output from tutorial recipe](https://archive.docs.nvidia.com/nsight-systems/2024.3/_images/recipe-tutorial.png)

<a id="commands"></a>
## Commands

**Info**

To find out report’s start and end time use **info** command.

Usage:

```
ImportNvtxt --cmd info -i [--input] arg
```

Example:

```
ImportNvtxt info Report.nsys-rep
Analysis start (ns) 83501026500000
Analysis end (ns)   83506375000000
```

**Create**

You can create a report file using existing NVTXT with **create** command.

Usage:

```
ImportNvtxt --cmd create -n [--nvtxt] arg -o [--output] arg [-m [--mode] mode_name mode_args]
```

Available modes are:

* **lerp** — insert with linear interpolation.
* **lin** — insert with linear equation.

Usage for **lerp** mode is:

```
--mode lerp --ns_a arg --ns_b arg [--nvtxt_a arg --nvtxt_b arg]
```

with:

* `ns_a` — a nanoseconds value.
* `ns_b` — a nanoseconds value (greater than `ns_a`).
* `nvtxt_a` — an nvtxt file’s time unit value corresponding to `ns_a` nanoseconds.
* `nvtxt_b` — an nvtxt file’s time unit value corresponding to `ns_b` nanoseconds.

If `nvtxt_a` and `nvtxt_b` are not specified, they are respectively set to nvtxt file’s minimum and maximum time value.

Usage for **lin** mode is:

```
--mode lin --ns_a arg --freq arg [--nvtxt_a arg]
```

with:

* `ns_a` — a nanoseconds value.
* `freq` — the nvtxt file’s timer frequency.
* `nvtxt_a` — an nvtxt file’s time unit value corresponding to `ns_a` nanoseconds.

If `nvtxt_a` is not specified, it is set to nvtxt file’s minimum time value.

**Examples:**

```
ImportNvtxt --cmd create -n Sample.nvtxt -o Report.nsys-rep
```

The output will be a new generated report file which can be opened and viewed by Nsight Systems.

**Merge**

To merge NVTXT file with an existing report file use **merge** command.

Usage:

```
ImportNvtxt --cmd merge -i [--input] arg -n [--nvtxt] arg -o [--output] arg [-m [--mode] mode_name mode_args]
```

Available modes are:

* **lerp** — insert with linear interpolation.
* **lin** — insert with linear equation.

Usage for **lerp** mode is:

```
--mode lerp --ns_a arg --ns_b arg [--nvtxt_a arg --nvtxt_b arg]
```

with:

* `ns_a` — a nanoseconds value.
* `ns_b` — a nanoseconds value (greater than `ns_a`).
* `nvtxt_a` — an nvtxt file’s time unit value corresponding to `ns_a` nanoseconds.
* `nvtxt_b` — an nvtxt file’s time unit value corresponding to `ns_b` nanoseconds.

If `nvtxt_a` and `nvtxt_b` are not specified, they are respectively set to nvtxt file’s minimum and maximum time value.

Usage for **lin** mode is:

```
--mode lin  --ns_a arg --freq arg [--nvtxt_a arg]
```

with:

* `ns_a` — a nanoseconds value.
* `freq` — the nvtxt file’s timer frequency.
* `nvtxt_a` — an nvtxt file’s time unit value corresponding to `ns_a` nanoseconds.

If `nvtxt_a` is not specified, it is set to nvtxt file’s minimum time value.

Time values in `<filename.nvtxt>` are assumed to be nanoseconds if no mode specified.

Example

```
ImportNvtxt --cmd merge -i Report.nsys-rep -n Sample.nvtxt -o NewReport.nsys-rep
```
