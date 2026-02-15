echo "================================================================="
echo "  gem5 Simulation Results Summary"
echo "================================================================="
for dir in ~/phase3/sim_results/*/; do
    config=$(basename "$dir")
    stats="$dir/stats.txt"
    [ ! -f "$stats" ] && continue
    echo ""
    echo "--- $config ---"
    grep -E "^(board.processor.cores.core.core|system\.cpu\.)?(simSeconds|commitedInsts|committedInsts|numCycles|ipc|cpi)" "$stats" | head -6
    grep "overallHits::total" "$stats" | head -3
    grep "overallMisses::total" "$stats" | head -3
    grep "overallMissRate::total" "$stats" | head -3
done
