import m5
from m5.objects import *
import argparse

parser = argparse.ArgumentParser()
parser.add_argument('--cpu-freq', type=str, default='1GHz')
parser.add_argument('--l2-size', type=str, default='256kB')
parser.add_argument('--binary', type=str, required=True)
args = parser.parse_args()

system = System()
system.clk_domain = SrcClockDomain()
system.clk_domain.clock = '1.6GHz'
system.clk_domain.voltage_domain = VoltageDomain()
system.mem_mode = 'timing'
system.mem_ranges = [AddrRange('512MB')]

system.cpu = X86MinorCPU()
system.cpu.clk_domain = SrcClockDomain()
system.cpu.clk_domain.clock = args.cpu_freq
system.cpu.clk_domain.voltage_domain = VoltageDomain()

system.cpu.icache = Cache(size='32kB', assoc=4, tag_latency=1, data_latency=1, response_latency=1, mshrs=4, tgts_per_mshr=8)
system.cpu.dcache = Cache(size='32kB', assoc=4, tag_latency=1, data_latency=1, response_latency=1, mshrs=4, tgts_per_mshr=8)

system.l2bus = L2XBar()
system.cpu.icache.mem_side = system.l2bus.cpu_side_ports
system.cpu.dcache.mem_side = system.l2bus.cpu_side_ports
system.cpu.icache_port = system.cpu.icache.cpu_side
system.cpu.dcache_port = system.cpu.dcache.cpu_side

system.l2cache = Cache(size=args.l2_size, assoc=8, tag_latency=10, data_latency=10, response_latency=10, mshrs=16, tgts_per_mshr=12)
system.l2cache.cpu_side = system.l2bus.mem_side_ports

system.membus = SystemXBar()
system.l2cache.mem_side = system.membus.cpu_side_ports
system.system_port = system.membus.cpu_side_ports

system.mem_ctrl = MemCtrl()
system.mem_ctrl.dram = DDR3_1600_8x8()
system.mem_ctrl.dram.range = system.mem_ranges[0]
system.mem_ctrl.port = system.membus.mem_side_ports

# X86 interrupt controller - must connect ports to membus
system.cpu.createInterruptController()
system.cpu.interrupts[0].pio = system.membus.mem_side_ports
system.cpu.interrupts[0].int_requestor = system.membus.cpu_side_ports
system.cpu.interrupts[0].int_responder = system.membus.mem_side_ports

process = Process()
process.cmd = [args.binary]
system.cpu.workload = process
system.cpu.createThreads()

system.workload = SEWorkload.init_compatible(args.binary)

root = Root(full_system=False, system=system)
m5.instantiate()

print(f"=== Starting simulation ===")
print(f"CPU Frequency: {args.cpu_freq}")
print(f"L2 Cache Size: {args.l2_size}")
print(f"============================")

exit_event = m5.simulate()
print(f"Exiting @ tick {m5.curTick()} because {exit_event.getCause()}")
