Name: kernel-image-rockchip64
Release: alt1
%define kernel_src_version	6.18
%define kernel_base_version	6.18
%define kernel_sublevel	.70
%define kernel_extra_version	%nil
%define kversion	%kernel_base_version%kernel_sublevel%kernel_extra_version
%define kernel_latest	latest
Version: %kversion

%define krelease	%release

%define flavour		%( s='%name'; printf %%s "${s#kernel-image-}" )
%define base_flavour	%( s='%flavour'; printf %%s "${s%%%%-*}" )
%define sub_flavour	%( s='%flavour'; expr + "$s" : '[[:digit:]]\\+\\.[[:digit:]]\\+$' >/dev/null && s=def; printf %%s "${s#*-}" )

# Build options
# You can change compiler version by editing this line:
%define kgcc_version	%__gcc_version_base

#Remove oss
%def_disable oss
## Don't edit below this line ##################################

%define modules_dir	/lib/modules/%kversion-%flavour-%krelease
%define kheaders_dir	%_prefix/include/linux-%kversion-%flavour
%define kbuild_dir	%_prefix/src/linux-%kversion-%flavour-%krelease
%define old_kbuild_dir	%_prefix/src/linux-%kversion-%flavour

%brp_strip_none /boot/*
%add_verify_elf_skiplist %modules_dir/*

Summary: The Linux kernel (the core of the Linux operating system)
License: GPL-2.0-only
Group: System/Kernel and hardware
Url: http://www.kernel.org/
Packager: Kernel Maintainers Team <kernel@packages.altlinux.org>

Patch0: %name-%version-%release.patch
# Armbian patches
Patch0001: 0001-Import-DTS-from-Armbian.patch
Patch0002: add-board-helios64.patch
Patch0003: board-bobcat-29x-net-phy-motorcomm-add-YT8512B-support.patch
Patch0004: board-firefly-rk3399-dts.patch
Patch0005: board-helios64-dts-fix-stability-issues.patch
Patch0006: board-helios64-remove-pcie-ep-gpios.patch
Patch0007: board-nanopc-t4-add-typec-dp.patch
Patch0008: board-nanopi-m4v2-dts-add-sound-card.patch
Patch0009: board-nanopi-m5-add-wifi-bt-ufs-and-misc.patch
Patch0010: board-nanopi-m5-enable-hdmi-sound.patch
Patch0011: board-nanopi-r2c-plus.patch
Patch0012: board-nanopi-r2s.patch
Patch0013: board-nanopi-r3s-fix-leds.patch
Patch0014: board-nanopi-r4s-pwmfan.patch
Patch0015: board-nanopi-zero2-enable-pcie.patch
Patch0016: board-odroidm1-add-nodes-for-i2c-pwm-uart-spi.patch
Patch0017: board-odroidm2-enable-hdmi-audio.patch
Patch0018: board-odroidm2-fix-for-ethernet.patch
Patch0019: board-odroidm2-fix-usbc-in-otg-mode.patch
Patch0020: board-odroidm2-support-for-vu8s-panel.patch
Patch0021: board-odroidvu8m-panel.patch
Patch0022: board-orangepi3b-add-uwe5622-wifi-bt-nodes.patch
Patch0023: board-orangepi5plus-fix-hym8563-irq-pin.patch
Patch0024: board-orangepi5pro-net-phy-motorcomm-Support-YT8531S-PHY-in-YT6801-Ethe.patch
Patch0025: board-orangepi5pro-net-stmmac-Add-generic-suspend-resume-helper-for-PCI.patch
Patch0026: board-orangepi5pro-net-stmmac-Add-glue-driver-for-Motorcomm-YT6801-ethe.patch
Patch0027: board-orangepi5pro-net-stmmac-dwmac-motorcomm-Fix-compilation-errors-an.patch
Patch0028: board-orangepi5pro-net-stmmac-dwmac-motorcomm-fix-eFUSE-MAC-Address-Rea.patch
Patch0029: board-orangepi5-sata-supply.patch
Patch0030: board-orangepi5-sd-drop-sdr104.patch
Patch0031: board-orangepi-r1-plus.patch
Patch0032: board-orangepi-rk3399-pcie.patch
Patch0033: board-pbp-add-dp-alt-mode.patch
Patch0034: board-radxa-e25-sdmmc0-fix.patch
Patch0035: board-radxa-e25-usb3-and-emmc-fix.patch
Patch0036: board-rk3328-roc-cc-dts-enable-dmc.patch
Patch0037: board-rk3328-roc-cc-dts-ram-profile.patch
Patch0038: board-rk3328-roc-pc-dts-ram-profile.patch
Patch0039: board-rk3328-roc-pc.patch
Patch0040: board-rock3a-0001-emmc-sfc.patch
Patch0041: board-rock3a-0002-usb3.patch
Patch0042: board-rock3a-0003-add-gpio-names.patch
Patch0043: board-rock5c-add-gpio-names.patch
Patch0044: board-rock64-mail-supply.patch
Patch0045: board-rockpi3-enable-dmc.patch
Patch0046: board-rockpi4-0003-arm64-dts-pcie.patch
Patch0047: board-rockpi-4a-cap-spi-nor-frequency.patch
Patch0048: board-rockpi-4b-cap-spi-nor-frequency.patch
Patch0049: board-rockpi-4c-cap-spi-nor-frequency.patch
Patch0050: board-rockpi4-gmac-describe-phy.patch
Patch0051: board-rockpi4-sound-dit-disabled-by-default.patch
Patch0052: board-rockpis-dts-fixes.patch
Patch0053: board-rockpro64-0001-Add-pcie-bus-scan-delay.patch
Patch0054: board-rockpro64-change-rx_delay-for-gmac.patch
Patch0055: board-rockpro64-fix-emmc.patch
Patch0056: board-rockpro64-fix-spi1-flash-speed.patch
Patch0057: board-rockpro64-work-led-heartbeat.patch
Patch0058: board-rocks0.patch
Patch0059: board-sakurapi-rk3308b-fix-vop-panel.patch
Patch0060: board-sakurapi-rk3308b-fix-wlan-broken.patch
Patch0061: board-sakurapi-rk3308b-spidev.patch
Patch0062: board-station-m2.patch
Patch0063: board-station-p2.patch
Patch0064: drv-bluetooth-hci-sprd-broken-park-link-quirk-v6.16-plus.patch
Patch0065: drv-spi-spidev-remove-warnings.patch
Patch0066: general-add-hdmi-mks-ips50-resolutions.patch
Patch0067: general-add-miniDP-dt-doc.patch
Patch0068: general-add-miniDP-virtual-extcon.patch
Patch0069: general-add-overlay-compilation-support.patch
Patch0070: general-add-overlay-configfs.patch
Patch0071: general-add-panel-simple-dsi.patch
Patch0072: general-add-xtx-spi-nor-chips.patch
Patch0073: general-ASoC-codecs-es8328-allow-sharing-LRCK-for-microphone.patch
Patch0074: general-can-4-rockchip_canfd-prevent-TX-stall-on-echo-skb-fail.patch
Patch0075: general-can-5-rockchip_canfd-retry-the-outstanding-TX-buffer.patch
Patch0076: general-can-6-rockchip_canfd-serialize-TX-state-and-command-wr.patch
Patch0077: general-cryptov1-trng.patch
Patch0078: general-disable-mtu-validation.patch
Patch0079: general-driver-tm16xx-led-driver.patch
Patch0080: general-drm-panel-add-yixian-yx0345-panel.patch
Patch0081: general-drm-rockchip-Set-dma-mask-to-64-bit.patch
Patch0082: general-dw-hdmi-qp-error2info-logging-k618.patch
Patch0083: general-dw-wdt-1-deassert-reset-before-register-access.patch
Patch0084: general-dw-wdt-2-check-reset-deassert-error.patch
Patch0085: general-dw-wdt-3-use-devm-reset-control-deasserted.patch
Patch0086: general-dw-wdt-4-hold-reset-across-suspend.patch
Patch0087: general-dw-wdt-5-clean-up-resume-error-paths.patch
Patch0088: general-dw-wdt-6-keep-reset-deasserted-on-failed-resume.patch
Patch0089: general-dw-wdt-7-fail-suspend-if-reset-assert-fails.patch
Patch0090: general-fix-es8316-kernel-panic.patch
Patch0091: general-fix-mmc-signal-voltage-before-reboot.patch
Patch0092: general-fortify-disable-colored-diagnostics-in-test_fortify.patch
Patch0093: general-hdmi-clock-fixes.patch
Patch0094: general-increase-spdif-dma-burst.patch
Patch0095: general-increasing_DMA_block_memory_allocation_to_2048.patch
Patch0096: general-pl330-01-fix-periodic-transfers.patch
Patch0097: general-pl330-02-add-support-for-interleaved-transfers.patch
Patch0098: general-pl330-04-bigger-mcode-buffer.patch
Patch0099: general-pl330-05-fix-unbalanced-power-down.patch
Patch0100: general-pl330-06-fix-buffer-underruns.patch
Patch0101: general-pmdomain-rockchip-put-only-the-clocks-that-were-got.patch
Patch0102: general-pm-runtime-01-stop-checking-barrier-return.patch
Patch0103: general-pm-runtime-02-make-barrier-return-void.patch
Patch0104: general-pm-runtime-03-allow-resume-retry.patch
Patch0105: general-possibility-of-disabling-rk808-rtc.patch
Patch0106: general-rk3328-dtsi-trb-ent-quirk.patch
Patch0107: general-rk3588-i2s-mclk-output-gate-1-bindings.patch
Patch0108: general-rk3588-i2s-mclk-output-gate-2-allow-grf-type-sys.patch
Patch0109: general-rk3588-i2s-mclk-output-gate-3-grf-header.patch
Patch0110: general-rk3588-i2s-mclk-output-gate-4-gate-grf-clocks.patch
Patch0111: general-rk3588-i2s-mclk-output-gate-5-ignore-unused.patch
Patch0112: general-rk808-configurable-switch-voltage-steps.patch
Patch0113: general-rockchip-overlays.patch
Patch0114: general-rt5651-add-mclk.patch
Patch0115: general-st7796-driver.patch
Patch0116: general-v4l2-iep-driver.patch
Patch0117: general-workaround-broadcom-bt-serdev.patch
Patch0118: HACK-Ignore-SError-to-enable-rk3399-PCIe-bus-enumera.patch
Patch0119: iommu-rockchip-drop-global-rk-ops-per-device-ops.patch
Patch0120: kernel-6.8-tools-cgroup-makefile.patch
Patch0121: media-0001-Add-rkvdec-Support-v5.patch
Patch0122: media-0002-media-rkvdec-remove-vb2_is_busy-check-in-rkvdec_s_ct.patch
Patch0123: media-0002-v4l2-core-Initialize-h264-frame_mbs_only_flag-.patch
Patch0124: media-0003-rk3568-disable-hantro-h264.patch
Patch0125: media-0007-add-verisilicon-AV1-iommu-driver.patch
Patch0126: media-0010-rk3588-rkvdec-vp9-vdpu381.patch
Patch0127: mmc-sdio-skip-cmd11-voltage-switch-when-already-1v8.patch
Patch0128: net-ethernet-realtek-add-r8169-LED-configuration-from-OF.patch
Patch0129: net-phy-realtek-add-rtl8211x-LED-configuration-from-OF.patch
Patch0130: net-usb-r8152-add-LED-configuration-from-OF.patch
Patch0131: orangepi5-ultra-hdmirx-dts-fix.patch
Patch0132: regulator-add-fan53200-driver.patch
Patch0133: rk3308-0001-pinctrl-slew-mux.patch
Patch0134: rk3308-acodec-vendor-driver.patch
Patch0135: rk3308-add-gmac-alias.patch
Patch0136: rk3308-add-missing-i2s-controllers.patch
Patch0137: rk3308-add-tsadc-driver.patch
Patch0138: rk3308-dts-legacy-cryptov2.patch
Patch0139: rk3308-dts-thermal-zones.patch
Patch0140: rk3308-fix-10mbit-ethernet.patch
Patch0141: rk3308-fix-uart-dma.patch
Patch0142: rk3308-internal-rgb-lcdc.patch
Patch0143: rk3308-vop-output.patch
Patch0144: rk3328-add-dmc-driver.patch
Patch0145: rk3328-add-rga-node.patch
Patch0146: rk3328-dtsi-spdif.patch
Patch0147: rk3328-dtsi-usb3-reset-properties.patch
Patch0148: rk3328-inno-usb3phy-driver.patch
Patch0149: rk3328-roc-cc-add-missing-nodes.patch
Patch0150: rk3399-add-sclk-i2sout-src-clock.patch
Patch0151: rk3399-dmc-polling-rate.patch
Patch0152: rk3399-dts-add-watchdog-reset-line.patch
Patch0153: rk3399-enable-dwc3-xhci-usb-trb-quirk.patch
Patch0154: rk3399-fix-pci-phy.patch
Patch0155: rk3399-fix-usb-phy.patch
Patch0156: rk3399-rp64-pcie-Reimplement-rockchip-PCIe-bus-scan-delay.patch
Patch0157: rk3399-rp64-pcie-retry-unstable-link.patch
Patch0158: rk3399-sd-drive-level-8ma.patch
Patch0159: rk3399-sd-pwr-pinctrl.patch
Patch0160: rk3399-unlock-temperature.patch
Patch0161: rk3399-usbc-notify-typec-dp-hpd-state-through-extcon.patch
Patch0162: rk3399-usbc-phy-phy-rockchip-inno-usb2-Decrease-delay-between-po.patch
Patch0163: rk3399-usbc-phy-rockchip-inno-usb2-More-robust-charger-detection.patch
Patch0164: rk3399-usbc-phy-rockchip-naneng-Add-fallback-for-old-DTs.patch
Patch0165: rk3399-usbc-Revert-usb-typec-tcpm-unregister-existing-source-cap.patch
Patch0166: rk3399-usbc-usb-dwc3-Extend-reset-quirk-support-to-include-role-.patch
Patch0167: rk3399-usbc-usb-dwc3-Track-the-power-state-of-usb3_generic_phy.patch
Patch0168: rk3399-usbc-usb-typec-altmodes-displayport-Respect-DP_CAP_RECEPT.patch
Patch0169: rk3399-usbc-usb-typec-tcpm-Fix-PD-devices-capabilities-registrat.patch
Patch0170: rk3399-usbc-usb-typec-tcpm-Unregister-altmodes-before-registerin.patch
Patch0171: rk3399-usbc-usb-typec-typec-extcon-Add-typec-extcon-bridge-drive.patch
Patch0172: rk3528-01-arm64-dts-rockchip-Add-PCIe-Gen2x1-controller-for-RK.patch
Patch0173: rk3528-02-arm64-dts-rockchip-Add-SFC-node-for-RK3528.patch
Patch0174: rk3528-10-phy-rockchip-inno-usb2-Add-support-for-RK3528.patch
Patch0175: rk3528-11-arm64-dts-rockchip-rk3528-Add-USB-controller-and-PHY-nodes.patch
Patch0176: rk3528-12-arm64-dts-rockchip-nanopi-zero2-Enable-USB.patch
Patch0177: rk3528-13-phy-rockchip-inno-usb2-fix-otg-timer-cleanup.patch
Patch0178: rk3528-14-arm64-dts-rockchip-nanopi-zero2-fix-ethernet-phy-reset.patch
Patch0179: rk3528-15-arm64-dts-rockchip-rock-2-enable-USB.patch
Patch0180: rk3528-16-arm64-dts-rockchip-rock-2-power-the-Wi-Fi-module.patch
Patch0181: rk3528-17-arm64-dts-rockchip-rock-2-run-the-SD-card-at-50-MHz.patch
Patch0182: rk3528-18-arm64-rockchip-rk3528-add-thermal-support-backport.patch
Patch0183: rk3528-19-arm64-dts-rockchip-rock-2a-enable-the-USB-3.0-port.patch
Patch0184: rk3528-net-dsa-realtek-fixes-for-radxa-e24c-switch-chip.patch
Patch0185: rk356x-add-164.82MHz-fractional-PLL-rate-for-HDMI.patch
Patch0186: rk356x-add-51.2MHz-PLL-rate-for-HDMI.patch
Patch0187: rk356x-add-rkvdec2-support.patch
Patch0188: rk356x-hdmi-add-31.5MHz-PLL-rate.patch
Patch0189: rk3576-0001-gpio-rockchip-set-input-direction-when-request-irq.patch
Patch0190: rk3576-0002-mmc-dw_mmc-rockchip-add-v2-tuning-support.patch
Patch0191: rk3576-0003-pmdomain-rockchip-add-always-on-support.patch
Patch0192: rk3576-0004-dt-bindings-pwm-rockchip-rk3576-pwm.patch
Patch0193: rk3576-0005-mfd-rockchip-add-mfpwm-driver.patch
Patch0194: rk3576-0006-pwm-rockchip-pwmv4-driver.patch
Patch0195: rk3576-0007-counter-rockchip-pwm-capture-driver.patch
Patch0196: rk3576-0008-arm64-dts-rk3576-add-pwm-nodes.patch
Patch0197: rk3576-0009-arm64-dts-rk3576-add-dma-coherent-pcie-gmac.patch
Patch0198: rk3576-0015-asoc-rockchip-sai-keep-32-bit-slots-in-provider-mode.patch
Patch0199: rk3588-0010-fix-clk-divisions-INLINE-REWORK.patch
Patch0200: rk3588-0025-add-missing-op-nodes.patch
Patch0201: rk3588-1010-arm64-dts-rock-5b-Slow-down-emmc-to-hs200.patch
Patch0202: rk3588-1040-board-khadas-edge2-add-nodes.patch
Patch0203: rk3588-1041-board-khadas-edge2-mcu.patch
Patch0204: rk3588-1051-board-nanopc-t6-fan-support.patch
Patch0205: rk3588-1052-board-nanopc-t6-fix-usb3-a.patch
Patch0206: rk3588-1064-arm64-dts-rockchip-Add-missing-hym8563-clock-frequen.patch
Patch0207: rk3588-1100-arm64-dts-rockchip-opi5-max-add-2nd-hdmi.patch
Patch0208: rk3588-1101-arm64-dts-rockchip-opi5-max-add-hdmi-sound.patch
Patch0209: rk3588-1102-arm64-dts-rockchip-opi5-compact-fix-bluetooth.patch
Patch0210: rk3588-1200-arm64-dts-rockchip-Enable-the-NPU-on-NanoPC-T6-LTS.patch
Patch0211: rk3588-1201-arm64-dts-rockchip-Enable-the-NPU-on-CM3588.patch
Patch0212: rk3588-1202-arm64-dts-rockchip-Enable-the-NPU-on-Turing-RK1.patch
Patch0213: rk3588-1210-arm64-dts-rockchip-Enable-HDMI1-and-audio-for-HDMI0and1.patch
Patch0214: rk3588-1211-arm64-dts-rk3588s-roc-pc-Enable-HDMI-audio.patch
Patch0215: rk3588-1212-arm64-dts-Automatic-fan-speed-and-USB-3.0-Type-A-por.patch
Patch0216: rk3588-1213-arm64-dts-rk3588s-roc-pc-Enable-USB-type-C-port.patch
Patch0217: rk3588-1230-can-rockchip-add-rk3588-can-support.patch
Patch0218: rk3588-Revert-drm-rockchip-dw_hdmi_qp-remove-attach-encoder-call.patch
Patch0219: rockchip-inno-usb2-keep-peripheral-phy-active-on-dcp.patch
Patch0220: temporary-workaround-dma-reset.patch
Patch0221: wifi-4003-add-bcm43342-chip.patch

# ALT Patches
Patch1000: 1000-drm_rockchip_dwhdmiqp-rockchip_attach_next_bridge_to_the_HDMI_bridge.patch
Patch1001: 1001-dsi-Add-maximum-per-lane-bit-rate-calculation.patch
Patch1002: 1002-dsi-Add-dphy_get_timing-support-for-multiple-PHY-types.patch
Patch2000: 2000-OrangePI5-Enable-UART0-and-pps_gpio.patch

ExclusiveArch: aarch64

%define make_target Image
%define image_path arch/%base_arch/boot/%make_target
%define arch_dir %base_arch
%define kvm_modules_dir arch/%arch_dir/kvm

# On some architectures (at least ppc64le) kernel image is ELF and
# eu-findtextrel will fail if it is not a DSO or PIE.
%add_verify_elf_skiplist /boot/vmlinuz-*

%define _unpackaged_files_terminate_build 1
%ifnarch ppc64le
%define _stripped_files_terminate_build 1
%endif

ExclusiveOS: Linux

Requires(pre,postun): bootloader-utils
Requires(pre,postun): kmod
Requires(pre,postun): mkinitrd

BuildRequires(pre): rpm-build-kernel
BuildRequires: banner
BuildRequires: bc
BuildRequires: dwarves >= 1.16
BuildRequires: flex
BuildRequires: gcc%kgcc_version
BuildRequires: gcc%kgcc_version-c++
BuildRequires: gcc%kgcc_version-plugin-devel
BuildRequires: kernel-source-%kernel_src_version
BuildRequires: kmod
BuildRequires: libdb4-devel
BuildRequires: libelf-devel
BuildRequires: libgmp-devel
BuildRequires: libmpc-devel
BuildRequires: lzma-utils
BuildRequires: openssl
BuildRequires: openssl-devel
BuildRequires: rsync
BuildRequires: zlib-devel
BuildRequires: u-boot-tools
Provides: kernel-modules-ipset-%flavour = %version-%release
Provides: kernel-modules-kvdo-%flavour = %version-%release
%if_enabled ccache
BuildRequires: ccache
%endif
%ifdef use_ccache
BuildRequires: ccache
%endif

%description
This package contains the Linux kernel %kernel_base_version that is used to boot and run
your system and supports ARM Rockchip SoC's:
    - px30
    - rk3308
    - rk3318
    - rk3326
    - rk3328
    - rk3368
    - rk3399
    - rk3399pro
    - rk3528
    - rk3562
    - rk3566
    - rk3568
    - rk3576
    - rk3582
    - rk3588
    - rk3588s

%package -n kernel-headers-%flavour
Summary: Header files for the Linux kernel
Group: Development/Kernel
Requires: kernel-headers-common
AutoReqProv: nocpp

%description -n kernel-headers-%flavour
This package makes Linux kernel headers corresponding to the Linux
kernel package %name-%version-%release available for building
userspace programs (if this version of headers is selected by
adjust_kernel_headers).

Since Linux 2.6.18 the kernel build system supports creation of
sanitized kernel headers for use in userspace (by deleting headers
which are not usable in userspace and removing #ifdef __KERNEL__
blocks from installed headers).  This package contains sanitized
headers instead of raw kernel headers which were present in some
previous versions of similar packages.

If possible, try to use glibc-kernheaders instead of this package.

%package -n kernel-headers-modules-%flavour
Summary: Headers and other files needed for building kernel modules
Group: Development/Kernel
Requires: gcc%kgcc_version
AutoReqProv: nocpp nopython nopython3

%description -n kernel-headers-modules-%flavour
This package contains header files, Makefiles and other parts of the
Linux kernel build system which are needed to build kernel modules for
the Linux kernel package %name-%version-%release.

If you need to compile a third-party kernel module for the Linux
kernel package %name-%version-%release, install this package
and specify %kbuild_dir as the kernel source
directory.

%prep
%setup -cT -n kernel-image-%flavour-%kversion-%krelease
rm -rf kernel-source-%kernel_src_version
tar -xf %kernel_src/kernel-source-%kernel_src_version.tar
%setup -D -T -n kernel-image-%flavour-%kversion-%krelease/kernel-source-%kernel_src_version
%define _default_patch_flags -s
%autopatch -p1

# this file should be usable both with make and sh (for broken modules
# which do not use the kernel makefile system)
echo 'export GCC_VERSION=%kgcc_version' > gcc_version.inc

subst 's/EXTRAVERSION[[:space:]]*=.*/EXTRAVERSION = %kernel_extra_version-%flavour-%krelease/g' Makefile
subst 's/CC.*$(CROSS_COMPILE)gcc/CC         := $(shell echo $${GCC_USE_CCACHE:+ccache}) $(CROSS_COMPILE)gcc-%kgcc_version/g' Makefile

# get rid of unwanted files resulting from patch fuzz
find . -name "*.orig" -delete -or -name "*~" -delete

%build
banner build
export ARCH=%base_arch
export KBUILD_BUILD_USER=$(echo %buildhost | sed 's/[-.].*//')
export KBUILD_BUILD_HOST='%{?disttag}%{!?disttag:%buildhost}'
export KBUILD_BUILD_TIMESTAMP="$(LC_ALL=C date -ud @$SOURCE_DATE_EPOCH)"
KernelVer=%kversion-%flavour-%krelease
echo "Configuring Kernel $KernelVer"
%make_build mrproper
make -s kernelversion | grep -Fx '%kversion-%flavour-%krelease'

#configuration construction
CONFIGS="config config-rockchip64"
scripts/kconfig/merge_config.sh -m $CONFIGS

%make_build oldconfig
%{?kconfig_hook}
make -s kernelrelease | grep -Fx '%kversion-%flavour-%krelease'
%make_build %make_target || {
	%make %make_target V=1
	exit 1
}
%make_build scripts_gdb
%make_build modules || {
	%make modules V=1
	exit 1
}
%ifarch aarch64
%make_build dtbs
%endif

echo "Kernel built $KernelVer"

%install
banner install
export ARCH=%base_arch
KernelVer=%kversion-%flavour-%krelease

install -Dp -m644 System.map %buildroot/boot/System.map-$KernelVer
install -Dp -m644 %image_path \
	%buildroot/boot/vmlinuz-$KernelVer
install -Dp -m644 .config %buildroot/boot/config-$KernelVer

%make_build modules_install INSTALL_MOD_PATH=%buildroot

install -d %buildroot%modules_dir/updates

# Move some modules to kernel-image package tree
# rmi2-core deps
install -d %buildroot%modules_dir/kernel/drivers/media-core/
mv %buildroot%modules_dir/kernel/drivers/media/common/videobuf2/ %buildroot%modules_dir/kernel/drivers/media-core/
mv %buildroot%modules_dir/kernel/drivers/media/mc/ %buildroot%modules_dir/kernel/drivers/media-core/
mv %buildroot%modules_dir/kernel/drivers/media/v4l2-core/videodev.ko* %buildroot%modules_dir/kernel/drivers/media-core/
# other deps
mv %buildroot%modules_dir/kernel/drivers/media/rc/rc-core.ko* %buildroot%modules_dir/kernel/drivers/media-core/
mv %buildroot%modules_dir/kernel/drivers/media/dvb-core/dvb-core.ko* %buildroot%modules_dir/kernel/drivers/media-core/
mv %buildroot%modules_dir/kernel/drivers/media/radio/tea575x.ko* %buildroot%modules_dir/kernel/drivers/media-core/

make dtbs_install INSTALL_DTBS_PATH=%buildroot/boot/devicetree/$KernelVer

mkdir -p %buildroot%kbuild_dir/arch/%arch_dir
install -d %buildroot%kbuild_dir
cp -a include %buildroot%kbuild_dir/include
cp -a arch/%arch_dir/include %buildroot%kbuild_dir/arch/%arch_dir
# Delete CONFIG_ files and stray .cmds
find %buildroot%kbuild_dir/include/config -name '[0-9A-Z]*' -delete
find %buildroot%kbuild_dir -name '*.cmd' -delete

# drivers-headers install
install -d %buildroot%kbuild_dir/drivers/scsi
install -d %buildroot%kbuild_dir/drivers/md
install -d %buildroot%kbuild_dir/drivers/usb/core
install -d %buildroot%kbuild_dir/drivers/net/wireless
install -d %buildroot%kbuild_dir/net/mac80211
install -d %buildroot%kbuild_dir/kernel
install -d %buildroot%kbuild_dir/lib
cp -a drivers/md/dm*.h \
	%buildroot%kbuild_dir/drivers/md/
cp -a drivers/usb/core/*.h \
	%buildroot%kbuild_dir/drivers/usb/core/
cp -a drivers/net/wireless/Kconfig \
	%buildroot%kbuild_dir/drivers/net/wireless/
cp -a lib/hexdump.c %buildroot%kbuild_dir/lib/
cp -a kernel/workqueue.c %buildroot%kbuild_dir/kernel/
cp -a net/mac80211/ieee80211_i.h \
	%buildroot%kbuild_dir/net/mac80211/
cp -a net/mac80211/sta_info.h \
	%buildroot%kbuild_dir/net/mac80211/

# Remove -Werror from Makefile for external modules
sed -i '/^KBUILD_.* += -Werror$/,+2d' Makefile

# Install files required for building external modules (in addition to headers)
KbuildFiles="
	Makefile
	Module.symvers
	arch/%arch_dir/Makefile
	scripts/pnmtologo
	scripts/mod/modpost
	scripts/mkmakefile
	scripts/mkversion
	scripts/link-vmlinux.sh
	scripts/mod/mk_elfconfig
	scripts/kconfig/conf
	scripts/mkcompile_h
	scripts/makelst
	scripts/Makefile.*
	scripts/Makefile
	scripts/modules-check.sh
	scripts/Kbuild.include
	scripts/kallsyms
	scripts/genksyms/genksyms
	scripts/basic/fixdep
	scripts/basic/hash
	scripts/extract-ikconfig
	scripts/conmakehash
	scripts/checkversion.pl
	scripts/checkincludes.pl
	scripts/checkconfig.pl
	scripts/bin2c
	scripts/gcc-version.sh
	scripts/gcc-goto.sh
	scripts/module.lds
	scripts/recordmcount.pl
	scripts/recordmcount.h
	scripts/recordmcount.c
	scripts/recordmcount
	scripts/gcc-x86_*-has-stack-protector.sh
	scripts/module-common.c
	scripts/module-common.lds
	scripts/subarch.include
	scripts/depmod.sh
	scripts/gcc-plugins/*.so
	scripts/ld-version.sh
	scripts/pahole-flags.sh
	scripts/check-local-export
	tools/objtool/objtool

	.config
	.kernelrelease
	gcc_version.inc
	System.map
       arch/%arch_dir/kernel/module.lds
"
for f in $KbuildFiles; do
	[ -e "$f" ] || continue
	[ -x "$f" ] && mode=755 || mode=644
	install -Dp -m$mode "$f" %buildroot%kbuild_dir/"$f"
done
cp -a scripts/gdb -t %buildroot%kbuild_dir/scripts

# Fix symlinks to kernel sources in /lib/modules
rm -f %buildroot%modules_dir/{build,source}
ln -s %kbuild_dir %buildroot%modules_dir/build

# Provide kbuild directory with old name (without %%krelease)
ln -s "$(relative %kbuild_dir %old_kbuild_dir)" %buildroot%old_kbuild_dir

# Provide kernel headers for userspace
%make_build headers_install INSTALL_HDR_PATH=%buildroot%kheaders_dir

#provide symlink to autoconf.h for back compat
pushd %buildroot%old_kbuild_dir/include/linux
ln -s ../generated/autoconf.h
ln -s ../generated/utsrelease.h
ln -s ../generated/uapi/linux/version.h
popd

# ghostify *.bin files
truncate -s0 %buildroot%modules_dir/modules.*.bin

%files
/boot/vmlinuz-%kversion-%flavour-%krelease
/boot/System.map-%kversion-%flavour-%krelease
/boot/config-%kversion-%flavour-%krelease
%dir %modules_dir
%modules_dir/modules.alias
%modules_dir/modules.builtin
%modules_dir/modules.builtin.modinfo
%modules_dir/modules.dep
%modules_dir/modules.devname
%modules_dir/modules.order
%modules_dir/modules.*dep
%modules_dir/modules.symbols
%ghost %modules_dir/modules.*.bin
%defattr(0600,root,root,0700)
%modules_dir/updates
%modules_dir/kernel
%exclude %modules_dir/build
/boot/devicetree/%kversion-%flavour-%krelease

%files -n kernel-headers-%flavour
%kheaders_dir

%files -n kernel-headers-modules-%flavour
%kbuild_dir
%old_kbuild_dir
%dir %modules_dir/
%modules_dir/build

%changelog
* Mon Dec 21 2026 Alexei Takaseev <taf@altlinux.org> 6.18.70-alt1
- v6.18.70 (2026-12-20).

* Sun Dec 20 2026 Alexei Takaseev <taf@altlinux.org> 6.18.69-alt1
- v6.18.69 (2026-12-19).

* Tue Dec 15 2026 Alexei Takaseev <taf@altlinux.org> 6.18.68-alt1
- v6.18.68 (2026-12-14).

* Sun Dec 06 2026 Alexei Takaseev <taf@altlinux.org> 6.18.67-alt1
- v6.18.67 (2026-12-06).
- config-rockchip64:
  + minor cleanup;
- config updates:
  + build VIRTIO_PCI into the kernel;
  + minor cleanup;
  + enable LRU_GEN (multi-gen LRU) by default (ALT#58459);
  + enable HW_RANDOM_TPM (see ALT#36373);
  + build VIRTIO_CONSOLE and HW_RANDOM_VIRTIO into the kernel;
  + enable BRIDGE_NF_EBTABLES_LEGACY (see ALT#60373);
  + disalbe CONFIG_NET_SCH_QFQ (see ALT#57934);
  + enable MCTP and its transports.
- Update patch 1000-drm_rockchip_dwhdmiqp-rockchip_attach_next_bridge_to_the_HDMI_bridge.patch

* Tue Dec 01 2026 Alexei Takaseev <taf@altlinux.org> 6.18.66-alt1
- v6.18.66 (2026-11-30).

* Tue Nov 24 2026 Alexei Takaseev <taf@altlinux.org> 6.18.65-alt1
- v6.18.65 (2026-11-23).
- libceph: add support for AES256KRB5 (aes256k) cephx keys (ALT#61355).

* Wed Nov 18 2026 Alexei Takaseev <taf@altlinux.org> 6.18.64-alt1
- v6.18.64 (2026-11-17).
- config: Enable CONFIG_MEMCG_V1=y, CONFIG_CPUSETS_V1=y.

* Wed Nov 11 2026 Alexei Takaseev <taf@altlinux.org> 6.18.63-alt1
- v6.18.63 (2026-11-10).

* Mon Nov 09 2026 Alexei Takaseev <taf@altlinux.org> 6.18.62-alt1
- v6.18.62 (2026-11-06).
- Re-applay patch 1000-drm_rockchip_dwhdmiqp-rockchip_attach_next_bridge_to_the_HDMI_bridge.patch

* Sat Oct 31 2026 Alexei Takaseev <taf@altlinux.org> 6.18.60-alt1
- v6.18.60 (2026-10-30).

* Wed Oct 28 2026 Alexei Takaseev <taf@altlinux.org> 6.18.59-alt2
- config-rockchip64:
    +CONFIG_CAN_ROCKCHIP_CANFD=m
    +CONFIG_INPUT_PWM_VIBRA=m
    +CONFIG_NET_DSA_REALTEK_MDIO=y
    +CONFIG_NET_DSA_REALTEK_RTL8365MB=m
    +CONFIG_NET_DSA_REALTEK_RTL8366RB=m
    +CONFIG_REALTEK_PHY_HWMON=y
    +# CONFIG_WLAN_VENDOR_ADMTEK is not set
    +CONFIG_FB_UVESA=m
    +CONFIG_SND_SOC_ES8311=m
    +CONFIG_SND_SOC_ES8389=m
    +# CONFIG_REALTEK_AUTOPM is not set
    +CONFIG_IIO_MUX=m
    -CONFIG_WLAN_UWE5622=m
    -CONFIG_RTL8189ES=m
    -CONFIG_RTL8192EU=m
    -CONFIG_RTL8723DS=m
    -CONFIG_SPARD_WLAN_SUPPORT=y
    -CONFIG_TTY_OVERY_SDIO=m
    -CONFIG_UNISOC_WIFI_PS=y

* Tue Oct 27 2026 Alexei Takaseev <taf@altlinux.org> 6.18.59-alt1
- v6.18.59 (2026-10-26).
- config-rockchip64:
    +CONFIG_VSI_IOMMU=y
    +CONFIG_PWM_ROCKCHIP_V4=y
    +CONFIG_ROCKCHIP_PWM_CAPTURE=y
    +CONFIG_STMMAC_LIBPCI=y
    +CONFIG_VIDEO_ROCKCHIP_IEP=m
    +CONFIG_MFD_ROCKCHIP_MFPWM=y

* Thu Oct 22 2026 Alexei Takaseev <taf@altlinux.org> 6.18.58-alt2
- Add backport patches:
    * 1001-dsi-Add-maximum-per-lane-bit-rate-calculation.patch
    * 1002-dsi-Add-dphy_get_timing-support-for-multiple-PHY-types.patch

* Thu Oct 22 2026 Alexei Takaseev <taf@altlinux.org> 6.18.58-alt1
- v6.18.58 (2026-10-21).

* Fri Oct 16 2026 Alexei Takaseev <taf@altlinux.org> 6.18.57-alt1
- v6.18.57 (2026-10-15).

* Mon Oct 12 2026 Alexei Takaseev <taf@altlinux.org> 6.18.56-alt1
- v6.18.56 (2026-10-11).

* Sun Oct 04 2026 Alexei Takaseev <taf@altlinux.org> 6.18.55-alt1
- v6.18.55 (2026-10-03).

* Sat Sep 26 2026 Alexei Takaseev <taf@altlinux.org> 6.18.54-alt1
- v6.18.54 (2026-09-25).

* Tue Sep 22 2026 Alexei Takaseev <taf@altlinux.org> 6.18.53-alt1
- v6.18.53 (2026-09-21).

* Tue Sep 15 2026 Alexei Takaseev <taf@altlinux.org> 6.18.52-alt2
- Add support Motorcomm YT6801:
    * config-rockchip64: CONFIG_DWMAC_MOTORCOMM=y

* Tue Sep 15 2026 Alexei Takaseev <taf@altlinux.org> 6.18.52-alt1
- v6.18.52 (2026-09-14).

* Sat Sep 12 2026 Alexei Takaseev <taf@altlinux.org> 6.18.51-alt1
- v6.18.51 (2026-09-11).
- spec: Use kirk to run LTP tests.
- config: CONFIG_RTW89_USB=m CONFIG_RTW89_8851BU=m CONFIG_RTW89_8852BU=m

* Tue Sep 08 2026 Alexei Takaseev <taf@altlinux.org> 6.18.50-alt1
- v6.18.50 (2026-09-07).

* Thu Sep 03 2026 Alexei Takaseev <taf@altlinux.org> 6.18.49-alt1
- v6.18.49 (2026-09-02).

* Sat Aug 29 2026 Alexei Takaseev <taf@altlinux.org> 6.18.48-alt1
- v6.18.48 (2026-08-28).

* Fri Aug 28 2026 Alexei Takaseev <taf@altlinux.org> 6.18.47-alt1
- v6.18.47 (2026-08-27).

* Mon Aug 24 2026 Alexei Takaseev <taf@altlinux.org> 6.18.46-alt1
- v6.18.46 (2026-08-23).

* Thu Aug 20 2026 Alexei Takaseev <taf@altlinux.org> 6.18.45-alt1
- v6.18.45 (2026-08-19).

* Mon Aug 10 2026 Alexei Takaseev <taf@altlinux.org> 6.18.44-alt1
- v6.18.44 (2026-08-09).

* Fri Aug 07 2026 Alexei Takaseev <taf@altlinux.org> 6.18.43-alt1
- v6.18.43 (2026-08-06).
- config: Increase 8250 runtime UARTs to 32

* Tue Aug 04 2026 Alexei Takaseev <taf@altlinux.org> 6.18.42-alt1
- v6.18.42 (2026-08-03).

* Fri Jul 31 2026 Alexei Takaseev <taf@altlinux.org> 6.18.41-alt1
- v6.18.41 (2026-07-30).

* Sat Jul 25 2026 Alexei Takaseev <taf@altlinux.org> 6.18.40-alt1
- v6.18.40 (2026-07-24).

* Sun Jul 19 2026 Alexei Takaseev <taf@altlinux.org> 6.18.39-alt1
- v6.18.39 (2026-07-18).

* Sun Jul 05 2026 Alexei Takaseev <taf@altlinux.org> 6.18.38-alt1
- v6.18.38 (2026-07-04).

* Sun Jun 28 2026 Alexei Takaseev <taf@altlinux.org> 6.18.37-alt1
- v6.18.37 (2026-06-27).

* Sat Jun 20 2026 Alexei Takaseev <taf@altlinux.org> 6.18.36-alt1
- v6.18.36 (2026-06-19).
- config: Enable CONFIG_I2C_MUX_MULE=m (thx antohami@).

* Wed Jun 10 2026 Alexei Takaseev <taf@altlinux.org> 6.18.35-alt1
- v6.18.35 (2026-06-09).
- Applied patches adding support for enabling automatic lockdown in UEFI Secure
  Boot mode (thx egori@).
- config: Enable LOCK_DOWN_IN_EFI_SECURE_BOOT=y.

* Tue Jun 02 2026 Alexei Takaseev <taf@altlinux.org> 6.18.34-alt1
- v6.18.34 (2026-06-01).

* Sun May 24 2026 Alexei Takaseev <taf@altlinux.org> 6.18.33-alt1
- v6.18.33 (2026-05-23).
- config: Enable CONFIG_LIVEPATCH=y

* Mon May 18 2026 Alexei Takaseev <taf@altlinux.org> 6.18.32-alt1
- v6.18.32 (2026-05-17).

* Sat May 16 2026 Alexei Takaseev <taf@altlinux.org> 6.18.31-alt1
- v6.18.31 (2026-05-15).

* Fri May 15 2026 Alexei Takaseev <taf@altlinux.org> 6.18.30-alt1
- v6.18.30 (2026-05-14).
- config: add selinux to CONFIG_LSM.

* Mon May 11 2026 Alexei Takaseev <taf@altlinux.org> 6.18.29-alt1
- v6.18.29 (2026-05-11).

* Fri May 08 2026 Alexei Takaseev <taf@altlinux.org> 6.18.28-alt1
- v6.18.28 (2026-05-08).

* Thu May 07 2026 Alexei Takaseev <taf@altlinux.org> 6.18.27-alt1
- v6.18.27 (2026-05-07).
- config: Enable platform and machine keyrings.
- config: Disable CONFIG_AX25.

* Fri May 01 2026 Alexei Takaseev <taf@altlinux.org> 6.18.26-alt1
- v6.18.26 (2026-04-30).

* Tue Apr 28 2026 Alexei Takaseev <taf@altlinux.org> 6.18.25-alt1
- v6.18.25 (2026-04-27).
- config: Disable CONFIG_MTD_TESTS.

* Thu Apr 23 2026 Alexei Takaseev <taf@altlinux.org> 6.18.24-alt1
- v6.18.24 (2026-04-22).

* Mon Apr 20 2026 Alexei Takaseev <taf@altlinux.org> 6.18.23-alt1
- v6.18.23 (2026-04-18).

* Mon Apr 13 2026 Alexei Takaseev <taf@altlinux.org> 6.18.22-alt1
- v6.18.22 (2026-04-11).
- config: Enable CONFIG_IPV6_SEG6_ options
- config: Install gdb scripts (CONFIG_GDB_SCRIPTS=y)

* Sat Apr 04 2026 Alexei Takaseev <taf@altlinux.org> 6.18.21-alt1
- v6.18.21 (2026-04-02).

* Sat Mar 28 2026 Alexei Takaseev <taf@altlinux.org> 6.18.20-alt1
- Update to v6.18.20 (2026-03-25).
- config: Enable USB_SERIAL_CONSOLE=y.

* Mon Mar 23 2026 Alexei Takaseev <taf@altlinux.org> 6.18.19-alt1
- v6.18.19 (2026-03-19).

* Tue Mar 17 2026 Alexei Takaseev <taf@altlinux.org> 6.18.18-alt1
- v6.18.18 (2026-03-13).
- netfs: Fix kernel BUG in netfs_limit_iter() for ITER_KVEC iterators.
- netfs: Fix NULL pointer dereference in netfs_unbuffered_write() on retry.

* Fri Mar 13 2026 Alexei Takaseev <taf@altlinux.org> 6.18.17-alt1
- v6.18.17 (2026-03-12).
- Update DTS for Rockchip from Armbian
- Update patches from Armbian

* Thu Mar 05 2026 Alexei Takaseev <taf@altlinux.org> 6.18.16-alt1
- v6.18.16 (2026-03-04).
- Update DTS for Rockchip from Armbian
- Update patches from Armbian

* Sat Feb 28 2026 Alexei Takaseev <taf@altlinux.org> 6.18.15-alt1
- v6.18.15 (2026-02-27).

* Fri Feb 27 2026 Alexei Takaseev <taf@altlinux.org> 6.18.14-alt1
- v6.18.14 (2026-02-26).

* Fri Feb 20 2026 Alexei Takaseev <taf@altlinux.org> 6.18.13-alt1
- v6.18.13 (2026-02-19).

* Tue Feb 17 2026 Alexei Takaseev <taf@altlinux.org> 6.18.12-alt1
- v6.18.12 (2026-02-16).

* Thu Feb 12 2026 Alexei Takaseev <taf@altlinux.org> 6.18.10-alt1
- v6.18.10 (2026-02-11).

* Sun Feb 08 2026 Alexei Takaseev <taf@altlinux.org> 6.18.9-alt1
- v6.18.9 (2026-02-06).
- config: CONFIG_LEDS_PCA955X_GPIO=y

* Sat Jan 31 2026 Alexei Takaseev <taf@altlinux.org> 6.18.8-alt1
- v6.18.8 (2026-01-30).
- Update DTS for Rockchip from Armbian
- Update patches from Armbian

* Sat Jan 24 2026 Alexei Takaseev <taf@altlinux.org> 6.18.7-alt1
- v6.18.7 (2026-01-23).

* Sun Jan 18 2026 Alexei Takaseev <taf@altlinux.org> 6.18.6-alt1
- v6.18.6 (2026-01-17).

* Mon Jan 12 2026 Alexei Takaseev <taf@altlinux.org> 6.18.5-alt1
- v6.18.5 (2026-01-11).

* Fri Jan 09 2026 Alexei Takaseev <taf@altlinux.org> 6.18.4-alt1
- v6.18.4 (2026-01-08).
- Update DTS for Rockchip from Armbian

* Thu Jan 08 2026 Alexei Takaseev <taf@altlinux.org> 6.18.3-alt1
- v6.18.3 (2026-01-02).

* Fri Dec 19 2025 Alexei Takaseev <taf@altlinux.org> 6.18.2-alt1
- v6.18.2 (2025-12-18).

* Sat Dec 13 2025 Alexei Takaseev <taf@altlinux.org> 6.18.1-alt1
- v6.18.1 (2025-12-12).
- config: CONFIG_SYSFB_SIMPLEFB=n, CONFIG_DRM_VESADRM=y, CONFIG_DRM_EFIDRM=y
- config: CONFIG_SND_SOC_AMD_RPL_ACP6x=m
- config-rockchip64: remove CONFIG_QRTR_MHI=m

* Tue Dec 02 2025 Alexei Takaseev <taf@altlinux.org> 6.18.0-alt1
- Update to v6.18 (2025-11-30).

* Mon Nov 03 2025 Alexei Takaseev <taf@altlinux.org> 6.18.0-alt0.rc4
- Update to v6.18-rc4 (2025-11-02).

* Sat Nov 01 2025 Alexei Takaseev <taf@altlinux.org> 6.18.0-alt0.rc3
- v6.18-rc3 (2025-10-26).

* Mon Oct 13 2025 Alexei Takaseev <taf@altlinux.org> 6.16.12-alt1
- v6.16.12 (2025-10-12).
- config: enable all accelerometers.
- config: Enable PS4/PS5 controllers.

* Tue Oct 07 2025 Alexei Takaseev <taf@altlinux.org> 6.16.11-alt1
- v6.16.11 (2025-10-06).
- config: Enable CONFIG_HID_UNIVERSAL_PIDFF=m.
- config-rockchip64: CONFIG_REGULATOR_AXP20X=y.

* Fri Oct 03 2025 Alexei Takaseev <taf@altlinux.org> 6.16.10-alt1
- v6.16.10 (2025-10-02).

* Fri Sep 26 2025 Alexei Takaseev <taf@altlinux.org> 6.16.9-alt1
- v6.16.9 (2025-09-25).
- config: Enable more OmniVision cameras (ALT#56101).
- config: Enable TPS68470 related options for Intel IPU3 cameras.
- config: Enable IPU6/MIPI cameras related options (IPU_BRIDGE, LJCA,
  DMABUF).

* Sat Sep 20 2025 Alexei Takaseev <taf@altlinux.org> 6.16.8-alt1
- v6.16.8 (2025-09-19).

* Sat Sep 13 2025 Alexei Takaseev <taf@altlinux.org> 6.16.7-alt1
- v6.16.7 (2025-09-11).
- config: Disable CONFIG_PSI_DEFAULT_DISABLED.

* Fri Aug 29 2025 Alexei Takaseev <taf@altlinux.org> 6.16.4-alt1
- v6.16.4 (2025-08-28).
- config: Build NVME as a module instead of built-in.
- config: Enable CONFIG_SCHED_CLASS_EXT=y.

* Sun Aug 24 2025 Alexei Takaseev <taf@altlinux.org> 6.16.3-alt1
- v6.16.3 (2025-08-23).

* Fri Aug 22 2025 Alexei Takaseev <taf@altlinux.org> 6.16.2-alt1
- v6.16.2 (2025-08-20).
- config: Enable RTRS and Security Infiniband options.
- config: Enable CONFIG_MLX5_DPLL=m.
- config: Enable NVMe TCP TLS and AUTH for host and target.

* Sat Aug 16 2025 Alexei Takaseev <taf@altlinux.org> 6.16.1-alt1
- v6.16.1 (2025-08-15).
- kiosk: add secureexec parameter.
- config: Enable CONFIG_X86_USER_SHADOW_STACK=y.
- config: Enable CONFIG_MTK_T7XX=m.

* Tue Jul 29 2025 Alexei Takaseev <taf@altlinux.org> 6.16.0-alt1
- v6.16 (2025-07-27) release.

* Mon Jun 30 2025 Alexei Takaseev <taf@altlinux.org> 6.16.0-alt0.rc3
- v6.16-rc3 (2025-06-22).

* Sat Jun 28 2025 Alexei Takaseev <taf@altlinux.org> 6.12.35-alt1
- v6.12.35 (2025-06-27).
- config: Disable CONFIG_NL80211_TESTMODE.
- config: Enable more RTW88 hardware

* Fri Jun 20 2025 Alexei Takaseev <taf@altlinux.org> 6.12.34-alt1
- v6.12.34 (2025-06-19).
- config: Enable more MediaTek wireless devices (ALT#54848).
- config: Enable build drivers for Software Defined Radio devices.
- config: Enable CONFIG_LEGACY_VSYSCALL_NONE=y.
- Split one big patch to original files from Armbian git
- Resolve conflict between 5aac41632fffe7eb4708d9e88e203a2cb13283c9 and
  rk3588-0132-phy-phy-rockchip-samsung-hdptx-Add-FRL-EARC-support.patch

* Wed Jun 11 2025 Alexei Takaseev <taf@altlinux.org> 6.12.33-alt1
- v6.12.33 (2025-06-10).

* Thu Jun 05 2025 Alexei Takaseev <taf@altlinux.org> 6.12.32-alt1
- v6.12.32 (2025-06-04).

* Sat May 31 2025 Alexei Takaseev <taf@altlinux.org> 6.12.31-alt1
- v6.12.31 (2025-05-29).
- config: enable more led-trigger configs config-aarch64: enable config
  of mchp23 spi sram.
- spec: Fix packaging modules.weakdep appeared after kmod update.
- config: Enable CONFIG_INIT_STACK_ALL_ZERO=y
- Update DTS for Rockchip from Armbian
- Update 0002-Armbian_rockchip64-6.12.patch

* Fri May 23 2025 Alexei Takaseev <taf@altlinux.org> 6.12.30-alt1
- v6.12.30 (2025-05-22).

* Mon May 19 2025 Alexei Takaseev <taf@altlinux.org> 6.12.29-alt1
- v6.12.29 (2025-05-18).

* Sat May 10 2025 Alexei Takaseev <taf@altlinux.org> 6.12.28-alt1
- v6.12.28 (2025-05-09).
- config-rk3588: Undo from 6.12.24-alt1 Disable No Safety Features Timestamping in PHY devices
- config-rk3588: CONFIG_IRQ_TIME_ACCOUNTING=y

* Tue May 06 2025 Alexei Takaseev <taf@altlinux.org> 6.12.27-alt1
- v6.12.27 (2025-05-05).

* Fri May 02 2025 Alexei Takaseev <taf@altlinux.org> 6.12.26-alt1
- v6.12.26 (2025-05-02).

* Mon Apr 28 2025 Alexei Takaseev <taf@altlinux.org> 6.12.25-alt1
- v6.12.25 (2025-04-25).

* Mon Apr 21 2025 Alexei Takaseev <taf@altlinux.org> 6.12.24-alt1
- v6.12.24 (2025-04-20).
- config-rk3588: Disable No Safety Features Timestamping in PHY devices
- config-rk3588: Remove obsolete REISERFS, ISDN-related and ATM-related modules and configuration options

* Fri Apr 11 2025 Alexei Takaseev <taf@altlinux.org> 6.12.23-alt1
- v6.12.23 (2025-04-10).

* Mon Apr 07 2025 Alexei Takaseev <taf@altlinux.org> 6.12.22-alt1
- v6.12.22 (2025-04-07).
- config: add prefix DISPLAY for CONFIG_DRM_DP_CEC, DRM_DP_AUX_CHARDEV.
- config: Enable CONFIG_SND_SOC_INTEL_AVS=m (ALT#53634).

* Mon Mar 31 2025 Alexei Takaseev <taf@altlinux.org> 6.12.21-alt1
- v6.12.21 (2025-03-28).
- arm64: dts: rockchip: add dts to support NP-504a board.
- config-rk3588: add some NIC, WiFi and USB devices

* Sun Mar 23 2025 Alexei Takaseev <taf@altlinux.org> 6.12.20-alt1
- v6.12.20 (2025-03-22).
- config: Disable obsolete input tablet drivers.
- config-aarch64: enable more configs of battery and charger.
- arm64: add dts for SoM NMS-SM-RK3568 and computer VSNF.466459.001 on
  its basis.

* Fri Mar 14 2025 Alexei Takaseev <taf@altlinux.org> 6.12.19-alt1
- v6.12.19 (2025-03-13).

* Sat Mar 08 2025 Alexei Takaseev <taf@altlinux.org> 6.12.18-alt1
- v6.12.18 (2025-03-07).
- Use overlays for change DTS

* Fri Feb 28 2025 Alexei Takaseev <taf@altlinux.org> 6.12.17-alt1
- v6.12.17 (2025-02-27).
- kiosk: MIN_UID 500 -> 1000.

* Thu Feb 27 2025 Alexei Takaseev <taf@altlinux.org> 6.12.16-alt2
- Sync patches with Amrbian rockchip64
- Merge all Armbian patches to one
- Sync kernel config woth Armbian rockchip64

* Sat Feb 22 2025 Alexei Takaseev <taf@altlinux.org> 6.12.16-alt1
- v6.12.16 (2025-02-21).

* Tue Feb 18 2025 Alexei Takaseev <taf@altlinux.org> 6.12.15-alt1
- v6.12.15 (2025-02-18).

* Tue Feb 18 2025 Alexei Takaseev <taf@altlinux.org> 6.12.14-alt1
- v6.12.14 (2025-02-17).
- Disable BLK_DEV_FD.
- config: Enable CONFIG_DRM_PANIC=y.

* Mon Feb 10 2025 Alexei Takaseev <taf@altlinux.org> 6.12.13-alt1
- v6.12.13 (2025-02-08).
- config: Enable CONFIG_TMPFS_INODE64=y.

* Mon Feb 03 2025 Alexei Takaseev <taf@altlinux.org> 6.12.12-alt1
- v6.12.12 (2025-02-01).

* Fri Jan 24 2025 Alexei Takaseev <taf@altlinux.org> 6.12.11-alt1
- v6.12.11 (2025-01-23).

* Sat Jan 18 2025 Alexei Takaseev <taf@altlinux.org> 6.12.10-alt1
- v6.12.10 (2025-01-17).

* Fri Jan 10 2025 Alexei Takaseev <taf@altlinux.org> 6.12.9-alt1
- v6.12.9 (2025-01-09).

* Mon Jan 06 2025 Alexei Takaseev <taf@altlinux.org> 6.12.8-alt1
- v6.12.8 (2025-01-02).

* Sun Dec 29 2024 Alexei Takaseev <taf@altlinux.org> 6.12.7-alt1
- v6.12.7 (2024-12-27).
- config: Enable more zram compression backends.
    * CONFIG_ACPI_APEI_EINJ=y
    * CONFIG_XEN_NETDEV_FRONTEND=m
    * CONFIG_DW_WATCHDOG=y
    * CONFIG_TRUSTED_KEYS=y

* Wed Dec 25 2024 Alexei Takaseev <taf@altlinux.org> 6.12.6-alt2
- build rockchip pmic drivers as built-in:
    * CONFIG_REGMAP_SPI=y
    * CONFIG_MFD_RK8XX=y
    * CONFIG_MFD_RK8XX_I2C=y
    * CONFIG_MFD_RK8XX_SPI=y
    * CONFIG_REGULATOR_RK808=y
    * CONFIG_PHY_ROCKCHIP_SNPS_PCIE3=y

* Fri Dec 20 2024 Alexei Takaseev <taf@altlinux.org> 6.12.6-alt1
- v6.12.6 (2024-12-19).

* Sun Dec 15 2024 Alexei Takaseev <taf@altlinux.org> 6.12.5-alt1
- Enable PREEMPT for low latency GPIO
- Use config-rk3588 and common config
- Build for rk3588
- Add patches from Armbian
