DEBUG_PLATFORM      = 1 <<  1
DEBUG_SYSTEM        = 1 <<  2
DEBUG_VENV 			= 1 <<  3
DEBUG_CPU           = 1 <<  4
DEBUG_RAM           = 1 <<  5
DEBUG_DISKS         = 1 <<  6
DEBUG_NETWORK       = 1 <<  7
DEBUG_SENSORS       = 1 <<  8
DEBUG_GPU           = 1 <<  9
DEBUG_GPU_AMD       = 1 << 10
DEBUG_GPU_NVIDIA    = 1 << 11

DEBUG =  DEBUG_CPU

if DEBUG:
	print('DEBUG')

if DEBUG & DEBUG_PLATFORM:
	import platform
	print(f'\nPLATFORM')
	print(f'platform {platform.platform()}')
	print(f'system {platform.system()}')
	print(f'node {platform.node()}')
	print(f'release {platform.release()}')
	print(f'version {platform.version()}')
	print(f'machine {platform.machine()}')
	if platform.system() == 'Linux':
		import pathlib
		cpuinfo = pathlib.Path('/proc/cpuinfo').read_text()
		print(f'modelname {next(line.split(':', 1)[1].strip()
				for line in cpuinfo.splitlines()
			if line.startswith('model name'))}')
	if platform.system() == 'Windows':
		import winreg
		key = winreg.OpenKey(
			winreg.HKEY_LOCAL_MACHINE,
			r'HARDWARE\DESCRIPTION\System\CentralProcessor\0',
		)
		cpu_name, _ = winreg.QueryValueEx(key, 'ProcessorNameString')
		print(f'modelname {cpu_name}')
	if platform.system() == 'Darwin':
		import subprocess
		cpu_name = subprocess.check_output(
			['sysctl', '-n', 'machdep.cpu.brand_string'],
			text=True,
		).strip()
		print(f'modelname {cpu_name}')
	print(f'processor {platform.processor()}')
	print(f'architecture {platform.architecture()}')
	print(f'uname {platform.uname()}')
	print(f'libc_ver {platform.libc_ver()}')

if DEBUG & DEBUG_PLATFORM | DEBUG & DEBUG_VENV:
	if 'platform' not in globals():
		import platform
	print(f'python_implementation {platform.python_implementation()}')
	print(f'python_version {platform.python_version()}')
	print(f'python_version_tuple {platform.python_version_tuple()}')
	print(f'python_branch {platform.python_branch()}')
	print(f'python_revision {platform.python_revision()}')
	print(f'python_build {platform.python_build()}')
	print(f'python_compiler {platform.python_compiler()}')

if DEBUG & DEBUG_SYSTEM:
	if 'psutil' not in globals():
		import psutil
	print(f'\nPSUTIL')
	print(f'boot_time {psutil.boot_time()}')
	print(f'users {psutil.users()}')
	print(f'pids {psutil.pids()}')
	print(f'current_process')
	for name, value in psutil.Process().as_dict().items():
		print(f'{name}: {value}')
	print(f'getloadavg {psutil.getloadavg()}')

if DEBUG & DEBUG_SYSTEM | DEBUG & DEBUG_CPU:
	if 'psutil' not in globals():
		import psutil
	print(f'\tcpu_percent polling\n')
	cpu_percent_per_thread = psutil.cpu_percent(percpu=True, interval=1)
	cpu_percent_total = sum(cpu_percent_per_thread) / len(cpu_percent_per_thread)
	print(f'cpu_freq {psutil.cpu_freq()}')
	print(f'cpu_count {psutil.cpu_count()}')
	print(f'cpu_percent_total {cpu_percent_total:.1f}')
	print(f'cpu_percent_per_thread {cpu_percent_per_thread}')
	print(f'cpu_stats {psutil.cpu_stats()}')
	print(f'cpu_times {psutil.cpu_times()}')
	print(f'cpu_times_percent {psutil.cpu_times_percent()}')

if DEBUG & DEBUG_SYSTEM | DEBUG & DEBUG_RAM:
	if 'psutil' not in globals():
		import psutil
	print(f'virtual_memory {psutil.virtual_memory()}')
	print(f'swap_memory {psutil.swap_memory()}')

if DEBUG & DEBUG_SYSTEM | DEBUG & DEBUG_DISKS:
	if 'psutil' not in globals():
		import psutil
	print(f'disk_partitions')
	for value in psutil.disk_partitions():
		if not (platform.system() == 'Linux' and value.device.startswith('/dev/loop')):
			print(f'{value}')
	print(f'disk_usage {psutil.disk_usage(".")}')
	print(f'disk_usage {psutil.disk_usage("/dev/sda1")}')
	print(f'disk_io_counters {psutil.disk_io_counters()}')

if DEBUG & DEBUG_SYSTEM | DEBUG & DEBUG_NETWORK:
	if 'psutil' not in globals():
		import psutil
	print(f'net_if_stats {psutil.net_if_stats()}') # adapter
	print(f'net_if_addrs {psutil.net_if_addrs()}') # configuration
	print(f'net_io_counters {psutil.net_io_counters()}') # throuput
	for connection in psutil.net_connections(): # aktive connections
		print(f'{connection}')

if DEBUG & DEBUG_SYSTEM | DEBUG & DEBUG_SENSORS:
	if 'psutil' not in globals():
		import psutil
	print(f'sensors_temperatures {psutil.sensors_temperatures()}')
	print(f'sensors_fans {psutil.sensors_fans()}')
	print(f'sensors_battery {psutil.sensors_battery()}')

if DEBUG & DEBUG_GPU | DEBUG & DEBUG_GPU_NVIDIA:
	try:
		import pynvml
		pynvml.nvmlInit()

		print(f'\nPYNVML')
		print(f'nvmlSystemGetDriverVersion {pynvml.nvmlSystemGetDriverVersion()}')
		print(f'nvmlSystemGetNVMLVersion {pynvml.nvmlSystemGetNVMLVersion()}')
		device_count = pynvml.nvmlDeviceGetCount()
		print(f'nvmlDeviceGetCount {device_count}')

		for index in range(device_count):
			handle = pynvml.nvmlDeviceGetHandleByIndex(index)
			print(f'\nGPU {index}')
			print(f'nvmlDeviceGetName {pynvml.nvmlDeviceGetName(handle)}')
			print(f'nvmlDeviceGetUUID {pynvml.nvmlDeviceGetUUID(handle)}')
			print(f'nvmlDeviceGetPciInfo {pynvml.nvmlDeviceGetPciInfo(handle)}')
			print(f'nvmlDeviceGetVbiosVersion {pynvml.nvmlDeviceGetVbiosVersion(handle)}')
			print(f'nvmlDeviceGetBoardId {pynvml.nvmlDeviceGetBoardId(handle)}')
			print(f'nvmlDeviceGetCudaComputeCapability {pynvml.nvmlDeviceGetCudaComputeCapability(handle)}')
			print(f'nvmlDeviceGetNumGpuCores {pynvml.nvmlDeviceGetNumGpuCores(handle)}')
			print(f'nvmlDeviceGetMemoryInfo {pynvml.nvmlDeviceGetMemoryInfo(handle)}')
			print(f'nvmlDeviceGetUtilizationRates {pynvml.nvmlDeviceGetUtilizationRates(handle)}')
			print(f'nvmlDeviceGetTemperature {pynvml.nvmlDeviceGetTemperature(handle, pynvml.NVML_TEMPERATURE_GPU)}')
			print(f'nvmlDeviceGetFanSpeed {pynvml.nvmlDeviceGetFanSpeed(handle)}')
			print(f'nvmlDeviceGetPowerUsage {pynvml.nvmlDeviceGetPowerUsage(handle)}')
			print(f'nvmlDeviceGetPowerManagementLimit {pynvml.nvmlDeviceGetPowerManagementLimit(handle)}')
			print(f'nvmlDeviceGetEnforcedPowerLimit {pynvml.nvmlDeviceGetEnforcedPowerLimit(handle)}')
			print(f'nvmlDeviceGetPersistenceMode {pynvml.nvmlDeviceGetPersistenceMode(handle)}')
			print(f'nvmlDeviceGetPerformanceState {pynvml.nvmlDeviceGetPerformanceState(handle)}')
			print(f'nvmlDeviceGetCurrentClocksThrottleReasons {pynvml.nvmlDeviceGetCurrentClocksThrottleReasons(handle)}')
			print(f'nvmlDeviceGetClockInfo {pynvml.nvmlDeviceGetClockInfo(handle, pynvml.NVML_CLOCK_SM)}')
			print(f'nvmlDeviceGetClockInfo {pynvml.nvmlDeviceGetClockInfo(handle, pynvml.NVML_CLOCK_MEM)}')
			print(f'nvmlDeviceGetClockInfo {pynvml.nvmlDeviceGetClockInfo(handle, pynvml.NVML_CLOCK_GRAPHICS)}')
			print(f'nvmlDeviceGetMaxClockInfo {pynvml.nvmlDeviceGetMaxClockInfo(handle, pynvml.NVML_CLOCK_SM)}')
			print(f'nvmlDeviceGetMaxClockInfo {pynvml.nvmlDeviceGetMaxClockInfo(handle, pynvml.NVML_CLOCK_MEM)}')
			print(f'nvmlDeviceGetMaxClockInfo {pynvml.nvmlDeviceGetMaxClockInfo(handle, pynvml.NVML_CLOCK_GRAPHICS)}')
			print(f'nvmlDeviceGetEncoderUtilization {pynvml.nvmlDeviceGetEncoderUtilization(handle)}')
			print(f'nvmlDeviceGetDecoderUtilization {pynvml.nvmlDeviceGetDecoderUtilization(handle)}')
			print('nvmlDeviceGetComputeRunningProcesses')
			for process in pynvml.nvmlDeviceGetComputeRunningProcesses(handle):
				for name, value in vars(process).items():
					print(f'{name}: {value}')
			print('nvmlDeviceGetGraphicsRunningProcesses')
			for process in pynvml.nvmlDeviceGetGraphicsRunningProcesses(handle):
				for name, value in vars(process).items():
					print(f'{name}: {value}')
	except Exception:
		pass

if DEBUG & DEBUG_GPU | DEBUG & DEBUG_GPU_AMD:
	try:
		# Redirect amdsmi stdout
		import contextlib
		import io
		with contextlib.redirect_stdout(io.StringIO()):
			import amdsmi

		amdsmi.amdsmi_init()
		print('\nAMDSMI')
		devices = amdsmi.amdsmi_get_processor_handles()
		print(f'device_count {len(devices)}')

		for index, device in enumerate(devices):
			print(f'\nGPU {index}')
			print(f'uuid {amdsmi.amdsmi_get_gpu_device_uuid(device)}')
			print(f'bdf {amdsmi.amdsmi_get_gpu_device_bdf(device)}')
			print(f'driver_info {amdsmi.amdsmi_get_gpu_driver_info(device)}')
			print(f'asic_info {amdsmi.amdsmi_get_gpu_asic_info(device)}')
			print(f'board_info {amdsmi.amdsmi_get_gpu_board_info(device)}')
			print(f'vbios_info {amdsmi.amdsmi_get_gpu_vbios_info(device)}')
			print(f'kfd_info {amdsmi.amdsmi_get_gpu_kfd_info(device)}')
			print(f'vram_usage {amdsmi.amdsmi_get_gpu_vram_usage(device)}')
			print(f'gpu_activity {amdsmi.amdsmi_get_gpu_activity(device)}')
			print(f'power_info {amdsmi.amdsmi_get_power_info(device)}')
			print(f'pcie_info {amdsmi.amdsmi_get_pcie_info(device)}')
			print(
				f'temperature_edge_current_millidegrees_c '
				f'{amdsmi.amdsmi_get_temp_metric(device, amdsmi.AmdSmiTemperatureType.EDGE, amdsmi.AmdSmiTemperatureMetric.CURRENT)}'
			)
			print(f'fan_speed_sensor_0 {amdsmi.amdsmi_get_gpu_fan_speed(device, 0)}')
			print(f'fan_speed_max_sensor_0 {amdsmi.amdsmi_get_gpu_fan_speed_max(device, 0)}')
			print(f'fan_rpms_sensor_0 {amdsmi.amdsmi_get_gpu_fan_rpms(device, 0)}')
			print(f'clock_GFX {amdsmi.amdsmi_get_clock_info(device, amdsmi.AmdSmiClkType.GFX)}')
			print(f'clock_MEM {amdsmi.amdsmi_get_clock_info(device, amdsmi.AmdSmiClkType.MEM)}')
			print(f'clock_SOC {amdsmi.amdsmi_get_clock_info(device, amdsmi.AmdSmiClkType.SOC)}')
			print(f'clock_DF {amdsmi.amdsmi_get_clock_info(device, amdsmi.AmdSmiClkType.DF)}')
			print(f'clock_SYS {amdsmi.amdsmi_get_clock_info(device, amdsmi.AmdSmiClkType.SYS)}')
			print(f'clock_PCIE {amdsmi.amdsmi_get_clock_info(device, amdsmi.AmdSmiClkType.PCIE)}')
			print(f'gpu_processes {amdsmi.amdsmi_get_gpu_process_list(device)}')
	except Exception:
		pass