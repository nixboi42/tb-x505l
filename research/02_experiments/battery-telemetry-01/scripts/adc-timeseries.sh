#!/bin/sh
# Read-only ADC time series. Args: samples interval_s
N=${1:-30}; T=${2:-20}; D=/sys/bus/iio/devices/iio:device0
echo "# boot_id=$(cat /proc/sys/kernel/random/boot_id)"
echo "epoch,uptime,vbat_sns_uV,vph_pwr_uV,usb_in_v_div16_uV,usb_in_i_uv,bat_id,chg_temp,die_temp,pmi632_tz"
i=0; while [ $i -lt $N ]; do
 echo "$(date +%s),$(cut -d' ' -f1 /proc/uptime),$(cat $D/in_voltage_vbat_sns_input),$(cat $D/in_voltage_vph_pwr_input),$(cat $D/in_voltage_usb_in_v_div_16_input),$(cat $D/in_voltage_usb_in_i_uv_input),$(cat $D/in_temp_bat_id_input),$(cat $D/in_temp_chg_temp_input),$(cat $D/in_temp_die_temp_input),$(cat /sys/class/thermal/thermal_zone0/temp)"
 i=$((i+1)); [ $i -lt $N ] && sleep $T
done
