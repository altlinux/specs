# check currently doesn't work for aarch64
%ifarch aarch64
%def_without check
%endif

Name: kernel-image-talos
Release: alt1
%define kernel_src_version	6.18
%define kernel_base_version	6.18
%define kernel_sublevel	.67
%define kernel_extra_version	%nil
%define kversion	%kernel_base_version%kernel_sublevel%kernel_extra_version
%define kernel_latest	latest
Version: %kversion

%define krelease	%release

%define flavour		%( s='%name'; printf %%s "${s#kernel-image-}" )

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

ExclusiveArch: x86_64 aarch64

%ifarch aarch64
%define make_target Image
%else
%define make_target bzImage
%endif

%define image_path arch/%base_arch/boot/%make_target

%ifarch %ix86 x86_64
%define arch_dir x86
%else
%define arch_dir %base_arch
%endif

%define kvm_modules_dir arch/%arch_dir/kvm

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
BuildRequires: libatomic-devel-static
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
%ifarch aarch64
BuildRequires: u-boot-tools
%endif
Provides: kernel-modules-ipset-%flavour = %version-%release
Provides: kernel-modules-kvdo-%flavour = %version-%release
%if_enabled ccache
BuildRequires: ccache
%endif
%ifdef use_ccache
BuildRequires: ccache
%endif

# for check
%{?!_without_check:%{?!_disable_check:
%ifarch x86_64
BuildRequires: qemu-system-x86-core
%endif
%ifarch aarch64
BuildRequires: qemu-system-aarch64-core
%endif
BuildRequires: glibc-devel-static
}}

%description
This package contains the Linux kernel %kernel_base_version that is used to boot and run
your system.

%package -n kernel-modules-drm-%flavour
Summary: The Direct Rendering Infrastructure modules
Group: System/Kernel and hardware
Provides:  kernel-modules-drm-%kversion-%flavour-%krelease = %version-%release
Provides:  kernel-modules-v4l-%flavour = %version-%release
Conflicts: kernel-modules-drm-%kversion-%flavour-%krelease < %version-%release
Conflicts: kernel-modules-drm-%kversion-%flavour-%krelease > %version-%release
Requires(pre,postun): kmod
Requires(pre,postun): %name = %EVR

%description -n kernel-modules-drm-%flavour
The Direct Rendering Infrastructure, also known as the DRI, is a framework
for allowing direct access to graphics hardware in a safe and efficient
manner.  It includes changes to the X server, to several client libraries,
and to the kernel.  The first major use for the DRI is to create fast
OpenGL implementations.

These are modules for your ALT Linux system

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
AutoReqProv: nocpp

%description -n kernel-headers-modules-%flavour
This package contains header files, Makefiles and other parts of the
Linux kernel build system which are needed to build kernel modules for
the Linux kernel package %name-%version-%release.

If you need to compile a third-party kernel module for the Linux
kernel package %name-%version-%release, install this package
and specify %kbuild_dir as the kernel source
directory.

%package checkinstall
Summary: Verify EFI-stub signature
Group: System/Kernel and hardware
Requires: %name = %EVR
Requires(post): rpm-pesign-checkinstall

%description checkinstall
Verify EFI-stub signature.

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
subst 's/CC.*$(CROSS_COMPILE)gcc/CC         := $(shell echo $${GCC_USE_CCACHE:+ccache}) gcc-%kgcc_version/g' Makefile

# get rid of unwanted files resulting from patch fuzz
find . -name "*.orig" -delete -or -name "*~" -delete

%build
banner build
export ARCH=%base_arch
export NPROCS=%__nprocs
KernelVer=%kversion-%flavour-%krelease

echo "Building Kernel $KernelVer"

%make_build mrproper

#configuration construction
CONFIGS="config-%_target_cpu"
scripts/kconfig/merge_config.sh -m $CONFIGS

%make_build oldconfig
%make_build %make_target || {
	%make %make_target V=1
	exit 1
}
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
%ifarch x86_64
mv %buildroot%modules_dir/kernel/drivers/media/rc/rc-core.ko* %buildroot%modules_dir/kernel/drivers/media-core/
mv %buildroot%modules_dir/kernel/drivers/media/dvb-core/dvb-core.ko* %buildroot%modules_dir/kernel/drivers/media-core/
%endif

%ifarch aarch64
make dtbs_install INSTALL_DTBS_PATH=%buildroot/boot/devicetree/$KernelVer
%endif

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
%ifarch %ix86 x86_64
	arch/x86/Makefile_32
	arch/x86/Makefile_32.cpu
%ifarch x86_64
	arch/x86/Makefile_64
%endif
%endif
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
%ifarch aarch64 ppc64le
       arch/%arch_dir/kernel/module.lds
%endif
"
for f in $KbuildFiles; do
	[ -e "$f" ] || continue
	[ -x "$f" ] && mode=755 || mode=644
	install -Dp -m$mode "$f" %buildroot%kbuild_dir/"$f"
done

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

# On some architectures (at least ppc64le) kernel image is ELF and
# eu-findtextrel will fail if it is not a DSO or PIE.
%add_verify_elf_skiplist /boot/vmlinuz-*

%define _unpackaged_files_terminate_build 1
%define _stripped_files_terminate_build 1

%check
banner check
KernelVer=%kversion-%flavour-%krelease
mkdir -p test
cd test
msg='Booted successfully'
gcc %optflags -s -static -xc -o init - <<__EOF__
#include <unistd.h>
#include <sys/reboot.h>
int main()
{
	static const char msg[] = "$msg\n";
	write(2, msg, sizeof(msg) - 1);
	reboot(RB_POWER_OFF);
	pause();
}
__EOF__
echo init | cpio -H newc -o > initrd.img
qemu_arch=%_arch
qemu_opts=""
console=ttyS0
%ifarch aarch64
qemu_opts="-machine accel=tcg,type=virt -cpu cortex-a57 -drive if=pflash,unit=0,format=raw,readonly,file=%_datadir/AAVMF/QEMU_EFI-pflash.raw"
%endif
timeout --foreground 600 qemu-system-"$qemu_arch" $qemu_opts -kernel %buildroot/boot/vmlinuz-$KernelVer -nographic -append console="$console" -initrd initrd.img > boot.log &&
grep -q "^$msg" boot.log &&
grep -qE '^(\[ *[0-9]+\.[0-9]+\] *)?reboot: Power down' boot.log || {
	cat >&2 boot.log
	echo >&2 'Marker not found'
	exit 1
}

%post checkinstall
check-pesign-helper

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
%exclude %modules_dir/kernel/drivers/accel/
%exclude %modules_dir/kernel/drivers/media/
%exclude %modules_dir/kernel/drivers/gpu/
%ifarch aarch64
# kernel/drivers/crypto/tegra/tegra-se.ko needs kernel/drivers/gpu/host1x/host1x.ko
# so move it to kernel-modules-drm package
%exclude %modules_dir/kernel/drivers/crypto/
/boot/devicetree/%kversion-%flavour-%krelease
%endif

%files -n kernel-headers-%flavour
%kheaders_dir

%files -n kernel-headers-modules-%flavour
%kbuild_dir
%old_kbuild_dir
%dir %modules_dir/
%modules_dir/build

%files -n kernel-modules-drm-%flavour
%modules_dir/kernel/drivers/gpu/
%modules_dir/kernel/drivers/accel/
%modules_dir/kernel/drivers/media/
%ifarch aarch64
%modules_dir/kernel/drivers/crypto/
%endif

%files checkinstall

%changelog
* Wed Dec 09 2026 Maxim Slipenko <maks1ms@altlinux.org> 6.18.67-alt1
- v6.18.67 (2026-12-06).

* Mon Nov 02 2026 Alexander Stepchenko <geochip@altlinux.org> 6.18.60-alt1
- v6.18.60 (2026-10-30).

* Wed Oct 28 2026 Alexander Stepchenko <geochip@altlinux.org> 6.18.59-alt1
- v6.18.59 (2026-10-26).
- Package accelerator modules with DRM modules to keep their dependencies together.
- config: enable ZRAM with zstd compression.
- config: enable HID multitouch and iPhone USB Ethernet as modules.
- config: enable IRQ time accounting.
- config: enable CONFIG_CRYPTO_CTS, CONFIG_GPU_BUDDY and
  CONFIG_HAVE_ARCH_GET_SECUREBOOT.
- config: synchronize Kerberos crypto selections.
- config: complete PPP, AMD XGBE/SFP and VFIO/IOMMUFD configuration.
- config: remove stale options and match upstream option ordering.
- config-x86_64: enable Intel VPU support as a module.
- config-x86_64: enable dynamic preemption with PREEMPT_NONE as the default.
- config-x86_64: enable ACPI platform profiles and build ACPI thermal as a module.
- config-aarch64: enable Rockchip RK3588 NPU support as a module.
- config-aarch64: enable CONFIG_ARM64_ERRATUM_4118414,
  CONFIG_ARM64_ERRATUM_3821522 and CONFIG_ARM64_WORKAROUND_BROKEN_AMU_CONSTCNT.

* Fri Sep 04 2026 Maxim Slipenko <maks1ms@altlinux.org> 6.18.49-alt1
- v6.18.49 (2026-09-02).
- config-aarch64: enable PCF8523 RTC support.
- config: enable CONFIG_NFT_SOCKET.
- config: enable CONFIG_IOMMUFD and CONFIG_VFIO_DEVICE_CDEV.
- config: enable CONFIG_IFB as a module.
- config: add support for AMD XGBE driver.
- config: enable NF_TABLES_ARP option.
- config: enable USB hiddev for apcupsd support.
- config: enable PPP and INFINIBAND_BNXT_RE.
- config: enable more options for CRI-U checkpoint/restore.
- config: enable CONFIG_UHID and CONFIG_INPUT_JOYDEV as modules.
- config-x86_64: enable CHECKPOINT_RESTORE.
- config: disable CONFIG_RT_GROUP_SCHED.

* Tue Jun 30 2026 Alexander Stepchenko <geochip@altlinux.org> 6.18.37-alt1
- v6.18.37 (2026-06-27).
- Applied patches adding support for enabling automatic lockdown in UEFI Secure
  Boot mode (thx egori@).
- config: enable LOCK_DOWN_IN_EFI_SECURE_BOOT=y.
- config-aarch64: enable CONFIG_ARM64_ERRATUM_4193714=y.
- config-aarch64: enable CONFIG_BCM2712_MIP=y.
- config: disable PAGE_TABLE_CHECK_ENFORCED.

* Mon May 04 2026 Alexander Stepchenko <geochip@altlinux.org> 6.18.26-alt1
- v6.18.26 (2026-04-30).
- config-x86_64: enable CONFIG_USB_UHCI_HCD
- config-x86_64: enable CONFIG_UNWIND_USER and CONFIG_HAVE_UNWIND_USER_FP
- config-x86_64: enable AMD GPU peer-to-peer DMA
- config: remove CONFIG_WARN_ALL_UNSEEDED_RANDOM option

* Tue Mar 17 2026 Alexander Stepchenko <geochip@altlinux.org> 6.18.18-alt1
- v6.18.18 (2026-03-13).
- config: update kernel config as per Talos 1.12.

* Mon Mar 02 2026 Alexander Stepchenko <geochip@altlinux.org> 6.12.74-alt1
- v6.12.74 (2026-02-19).
- Use Talos 1.11 kernel configuration as a reference.
- config: disable IMA support.
- config: increase maximum CPU support from 512 to 8192/4096.
- config: enable io.latency cgroup controller.
- config: enable zswap.
- config-x86_64: enable ISCSI IBFT.
- config: enable InfiniBand user-space management and RDMA.
- config-x86_64: refactor HW_RANDOM configuration.
- config-x86_64: enable bootloader control.
- config: enable Infiniband IRDMA support.
- config: enable ublk support.
- config-aarch64: move more configs to modules on aarch64.
- config-aarch64: enable panthor driver.
- spec: do not package -domU kernels.

* Tue Nov 25 2025 Alexander Stepchenko <geochip@altlinux.org> 6.12.59-alt1
- v6.12.59 (2025-11-24).
- config: enable CONFIG_MEMCG_V1=y.
- config-x86_64: enable CONFIG_MITIGATION_VMSCAPE=y.

* Tue Sep 09 2025 Alexander Stepchenko <geochip@altlinux.org> 6.12.45-alt1
- v6.12.45 (2025-09-04)
- Introduce EFI-stub signature verification back

* Fri Sep 05 2025 Alexander Stepchenko <geochip@altlinux.org> 6.12.44-alt1
- v6.12.44 (2025-08-28)
- config: Disable gcc plugins to comply with licensing rules
- config: Disable CONFIG_MODULE_SIG_FORCE
- config-x86_64: Enable AMD encrypted memory
- config: Enable CONFIG_MITIGATION_TSA
- config-x86_64: Enable F71808E watchdog driver
- config: Enable CPUSETS_V1 cgroups controller
- config: Enable CONFIG_VHOST_ENABLE_FORK_OWNER_CONTROL=y

* Tue Jul 29 2025 Alexander Stepchenko <geochip@altlinux.org> 6.12.40-alt1
- v6.12.40 (2025-07-24)

* Thu Jul 17 2025 Alexander Stepchenko <geochip@altlinux.org> 6.12.38-alt1
- v6.12.38 (2025-07-14)
- config-aarch64: Move many configs back to built-in
- config-aarch64: Disable panthor driver
- config: Disable ZSWAP
- config: Disable CONFIG_BLK_CGROUP_IOLATENCY
- config: Disable InfiniBand user-space management and RDMA

* Mon Jun 30 2025 Alexander Stepchenko <geochip@altlinux.org> 6.12.35-alt1
- Update to v6.12.35 (2025-06-27)

* Thu Jun 26 2025 Alexander Stepchenko <geochip@altlinux.org> 6.12.34-alt1
- Update to v6.12.34 (2025-06-19)
- config: Enable CONFIG_BLK_CGROUP_IOLATENCY=y

* Tue Jun 10 2025 Alexander Stepchenko <geochip@altlinux.org> 6.12.32-alt1
- Update to v6.12.32 (2025-06-04)
- config-x86_64: Enable CONFIG_MITIGATION_ITS=y
- config: Enable CONFIG_NFT_CONNLIMIT=y
- config: Disable IMA support

* Wed May 28 2025 Alexander Stepchenko <geochip@altlinux.org> 6.12.30-alt1
- Update to v6.12.30 (2025-05-22).
- config: Update config.
- spec: Fix packaging modules.weakdep appeared after kmod update.

* Mon Apr 14 2025 Alexander Stepchenko <geochip@altlinux.org> 6.12.23-alt1
- Update to v6.12.23 (2025-04-10).
- Move kernel/drivers/crypto to drm package.
- Remove checkinstall package.

* Thu Jan 16 2025 Alexander Stepchenko <geochip@altlinux.org> 6.12.9-alt1
- Remove accelerators related modules
- Remove RADIO_TEA575X module installation
- Remove NVIDIA and DisplayPort Alternate Mode driver modules
- Remove modules packages nouveau and staging
- Only build for x86_64 and aarch64
- Use config similiar to Talos Linux

* Thu Jan 09 2025 Kernel Bot <kernelbot@altlinux.org> 6.12.9-alt1
- v6.12.9 (2025-01-09).

* Thu Jan 02 2025 Kernel Bot <kernelbot@altlinux.org> 6.12.8-alt1
- v6.12.8 (2025-01-02).

* Fri Dec 27 2024 Kernel Bot <kernelbot@altlinux.org> 6.12.7-alt1
- v6.12.7 (2024-12-27).
- config: Enable more zram compression backends.
- config: Disable CONFIG_ATM.
- config-aarch64: enable more configs for Qualcomm Platforms support.

* Fri Dec 20 2024 Kernel Bot <kernelbot@altlinux.org> 6.12.6-alt1
- v6.12.6 (2024-12-19).

* Sun Dec 15 2024 Vitaly Chikunov <vt@altlinux.org> 6.12.5-alt2
- spec: Fix ExclusiveArch conditionals.

* Sun Dec 15 2024 Kernel Bot <kernelbot@altlinux.org> 6.12.5-alt1
- v6.12.5 (2024-12-14).

* Fri Dec 13 2024 Vitaly Chikunov <vt@altlinux.org> 6.12.4-alt2
- spec: Add -rt flavor to be built from the same source tree.

* Mon Dec 09 2024 Kernel Bot <kernelbot@altlinux.org> 6.12.4-alt1
- v6.12.4 (2024-12-09).
- config-aarch64: add Qualcomm SoCs based devices support.

* Fri Dec 06 2024 Kernel Bot <kernelbot@altlinux.org> 6.12.3-alt1
- v6.12.3 (2024-12-06).

* Thu Dec 05 2024 Kernel Bot <kernelbot@altlinux.org> 6.12.2-alt1
- v6.12.2 (2024-12-05).

* Fri Nov 22 2024 Kernel Bot <kernelbot@altlinux.org> 6.12.1-alt1
- v6.12.1 (2024-11-22).
- config: Enable CONFIG_NVME_HWMON=y.
- config: Enable CONFIG_HWMON=y.

* Mon Nov 18 2024 Vitaly Chikunov <vt@altlinux.org> 6.12.0-alt1
- Update to v6.12 (2024-11-17).

* Sun Nov 10 2024 Vitaly Chikunov <vt@altlinux.org> 6.12.0-alt0.rc7
- Update to v6.12-rc7 (2024-11-10).

* Mon Nov 04 2024 Vitaly Chikunov <vt@altlinux.org> 6.12.0-alt0.rc6
- Update to v6.12-rc6 (2024-11-03).

* Sun Oct 27 2024 Vitaly Chikunov <vt@altlinux.org> 6.12.0-alt0.rc5
- Update to v6.12-rc5 (2024-10-27).
- config: Enable CONFIG_SCSI_MPI3MR=m (ALT#51728).
- config: CONFIG_SQUASHFS=y.

* Mon Oct 21 2024 Vitaly Chikunov <vt@altlinux.org> 6.12.0-alt0.rc4
- Update to v6.12-rc4 (2024-10-20).

* Mon Oct 14 2024 Vitaly Chikunov <vt@altlinux.org> 6.12.0-alt0.rc3
- Update to v6.12-rc3 (2024-10-13).
- spec: headers-modules: Install scripts/module-common.c.

* Mon Oct 07 2024 Vitaly Chikunov <vt@altlinux.org> 6.12.0-alt0.rc2
- Update to v6.12-rc2 (2024-10-06).

* Mon Sep 30 2024 Vitaly Chikunov <vt@altlinux.org> 6.12.0-alt0.rc1
- Rebase to v6.12-rc1 (2024-09-29).

* Mon Sep 30 2024 Vitaly Chikunov <vt@altlinux.org> 6.11.1-alt1
- Update to v6.11.1 (2024-09-30).
- config: Enable CONFIG_FPROBE=y.
- config: Enable CONFIG_WDAT_WDT=m.
- config: Enable more Realtek Wi-Fi drivers.
- config: Enable CONFIG_ATH12K=m (Wi-Fi 7).
- config: Enable CONFIG_AMD_PMF=m.
- config: CONFIG_DRM_XE=m.
- config: Enable CONFIG_IOMMUFD=m.
- config: Enable CONFIG_INTEL_TPMI=m.

* Sun Sep 15 2024 Vitaly Chikunov <vt@altlinux.org> 6.11.0-alt1
- Update to v6.11 (2024-09-15) release.
- config: Enable more Intel drivers.

* Sun Sep 08 2024 Vitaly Chikunov <vt@altlinux.org> 6.11.0-alt0.rc7
- Update to v6.11-rc7 (2024-09-08).
- altha: Remove sentinel elements from sysctl tables.
- config: Enable DRM_ACCEL drivers.
- config: Enable some Intel audio-related settings.

* Mon Sep 02 2024 Vitaly Chikunov <vt@altlinux.org> 6.11.0-alt0.rc6
- Update to v6.11-rc6 (2024-09-01).

* Sun Aug 25 2024 Vitaly Chikunov <vt@altlinux.org> 6.11.0-alt0.rc5
- Update to v6.11-rc5 (2024-08-25).
- config: CONFIG_SERIAL_SC16IS7XX_SPI=m.
- arm64: Add dts for SoM NMS-SM-RK3568.

* Sun Aug 18 2024 Vitaly Chikunov <vt@altlinux.org> 6.11.0-alt0.rc4
- Update to v6.11-rc4 (2024-08-18).
- config: Enable CONFIG_EDAC_DEBUG=y.
- spec: Add kernel-new provides for testing newest kernels.

* Mon Aug 12 2024 Vitaly Chikunov <vt@altlinux.org> 6.11.0-alt0.rc3
- Update to v6.11-rc3 (2024-08-11).
- spec: Remove devicetree symlinking for old u-boot.

* Mon Aug 05 2024 Vitaly Chikunov <vt@altlinux.org> 6.11.0-alt0.rc2
- Update to v6.11-rc2 (2024-08-04).

* Mon Jul 29 2024 Vitaly Chikunov <vt@altlinux.org> 6.11.0-alt0.rc1
- Rebase to v6.11-rc1 (2024-07-28).

* Sat Jul 27 2024 Kernel Bot <kernelbot@altlinux.org> 6.10.2-alt1
- v6.10.2 (2024-07-27).

* Wed Jul 24 2024 Kernel Bot <kernelbot@altlinux.org> 6.10.1-alt1
- v6.10.1 (2024-07-24).
- config-aarch64: CONFIG_NR_CPUS=512.
- config: Enable CONFIG_MHI_WWAN_CTRL (ALT#50941).

* Mon Jul 15 2024 Vitaly Chikunov <vt@altlinux.org> 6.10.0-alt1
- Update to v6.10 (2024-07-14).

* Mon Jul 08 2024 Vitaly Chikunov <vt@altlinux.org> 6.10.0-alt0.rc7
- Update to v6.10-rc7 (2024-07-07).

* Thu Jul 04 2024 Vitaly Chikunov <vt@altlinux.org> 6.10.0-alt0.rc6
- Update to v6.10-rc6 (2024-06-30).

* Sun Jun 30 2024 Vitaly Chikunov <vt@altlinux.org> 6.10.0-alt0.rc5
- v6.10-rc5 (2024-06-23).

* Fri Jun 21 2024 Kernel Bot <kernelbot@altlinux.org> 6.9.6-alt1
- v6.9.6 (2024-06-21).

* Sun Jun 16 2024 Kernel Bot <kernelbot@altlinux.org> 6.9.5-alt1
- v6.9.5 (2024-06-16).

* Wed Jun 12 2024 Kernel Bot <kernelbot@altlinux.org> 6.9.4-alt1
- v6.9.4 (2024-06-12).

* Thu May 30 2024 Kernel Bot <kernelbot@altlinux.org> 6.9.3-alt1
- v6.9.3 (2024-05-30).

* Sat May 25 2024 Kernel Bot <kernelbot@altlinux.org> 6.9.2-alt1
- v6.9.2 (2024-05-25).

* Fri May 17 2024 Kernel Bot <kernelbot@altlinux.org> 6.9.1-alt1
- v6.9.1 (2024-05-17).

* Wed May 15 2024 Gleb F-Malinovskiy <glebfm@altlinux.org> 6.9.0-alt2
- Bumped release to pesign with the new key.

* Tue May 14 2024 Vitaly Chikunov <vt@altlinux.org> 6.9.0-alt1
- Rebase to v6.9 (2024-05-12).

* Thu May 02 2024 Kernel Bot <kernelbot@altlinux.org> 6.8.9-alt1
- v6.8.9 (2024-05-02).

* Sat Apr 27 2024 Kernel Bot <kernelbot@altlinux.org> 6.8.8-alt1
- v6.8.8 (2024-04-27).
- Restore kernel and kernel-headers provides.
- config: CONFIG_CONSOLE_LOGLEVEL_QUIET=3 (ALT#50098).

* Wed Apr 17 2024 Kernel Bot <kernelbot@altlinux.org> 6.8.7-alt1
- v6.8.7 (2024-04-17).

* Sat Apr 13 2024 Kernel Bot <kernelbot@altlinux.org> 6.8.6-alt1
- v6.8.6 (2024-04-13).
- config: DYNAMIC_DEBUG=y (ALT#50002).

* Thu Apr 11 2024 Vitaly Chikunov <vt@altlinux.org> 6.8.5-alt1
- Update to v6.8.5 (2024-04-10).

* Fri Apr 05 2024 Kernel Bot <kernelbot@altlinux.org> 6.8.4-alt1
- v6.8.4 (2024-04-04).

* Thu Apr 04 2024 Kernel Bot <kernelbot@altlinux.org> 6.8.3-alt1
- v6.8.3 (2024-04-03).

* Wed Mar 27 2024 Kernel Bot <kernelbot@altlinux.org> 6.8.2-alt1
- v6.8.2 (2024-03-26).

* Sat Mar 16 2024 Kernel Bot <kernelbot@altlinux.org> 6.8.1-alt1
- v6.8.1 (2024-03-15).

* Tue Mar 12 2024 Vitaly Chikunov <vt@altlinux.org> 6.8.0-alt1
- Rebase to v6.8 (2024-03-10).

* Wed Mar 06 2024 Kernel Bot <kernelbot@altlinux.org> 6.7.9-alt1
- v6.7.9 (2024-03-06).

* Sun Mar 03 2024 Kernel Bot <kernelbot@altlinux.org> 6.7.8-alt1
- v6.7.8 (2024-03-02).

* Fri Mar 01 2024 Kernel Bot <kernelbot@altlinux.org> 6.7.7-alt1
- v6.7.7 (2024-03-01).

* Sat Feb 24 2024 Kernel Bot <kernelbot@altlinux.org> 6.7.6-alt1
- v6.7.6 (2024-02-23).
- config-aarch64: Do not disable CONFIG_DEBUG_INFO_BTF.

* Sun Feb 18 2024 Vitaly Chikunov <vt@altlinux.org> 6.7.5-alt1
- v6.7.5 (2024-02-16) (based on un-def/sisyphus).

* Sat Feb 17 2024 Kernel Bot <kernelbot@altlinux.org> 1:6.6.17-alt1
- v6.6.17 (2024-02-16).
