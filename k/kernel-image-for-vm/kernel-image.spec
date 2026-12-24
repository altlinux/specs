Name: kernel-image-for-vm
Release: alt1
%define kernel_src_version	6.18
%define kernel_base_version	6.18
%define kernel_sublevel 	.71
%define kernel_extra_version	%nil
%define kversion	%kernel_base_version%kernel_sublevel%kernel_extra_version
%define kernel_latest	latest
Version: %kversion

%define krelease	%release

%define flavour		%( s='%name'; printf %%s "${s#kernel-image-}" )
%define base_flavour	%( s='%flavour'; printf %%s "${s%%%%-*}" )
%define sub_flavour	%( s='%flavour'; expr + "$s" : '[[:digit:]]\\+\\.[[:digit:]]\\+$' >/dev/null && s=def; printf %%s "${s#*-}" )
%define is_main	%([ "%sub_flavour" = def ] && echo 1 || echo 0)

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
Url: https://www.kernel.org/
VCS: https://git.kernel.org/pub/scm/linux/kernel/git/stable/linux.git
Packager: Kernel Maintainers Team <kernel@packages.altlinux.org>

Patch0: %name-%version-%release.patch

%if "%sub_flavour" == "pae"
ExclusiveArch: i586
%elif "%base_flavour" == "rt"
ExclusiveArch: x86_64 aarch64
%else
ExclusiveArch: i586 x86_64 ppc64le aarch64 armh
%endif

%ifarch ppc64le
%define make_target vmlinux
%elifarch aarch64
%define make_target Image
%elifarch %arm
%define make_target zImage
%else
%define make_target bzImage
%endif

%ifarch ppc64le
%define image_path %make_target.stripped
%else
%define image_path arch/%base_arch/boot/%make_target
%endif

%ifarch %ix86 x86_64
%define arch_dir x86
%else
%define arch_dir %base_arch
%endif

%define kvm_modules_dir arch/%arch_dir/kvm

# On some architectures (at least ppc64le) kernel image is ELF and
# eu-findtextrel will fail if it is not a DSO or PIE.
%add_verify_elf_skiplist /boot/vmlinuz-*

%define _unpackaged_files_terminate_build 1
%ifnarch ppc64le
%define _stripped_files_terminate_build 1
%endif

ExclusiveOS: Linux

%if %is_main
Provides: kernel = %kversion
Provides: kernel-%kernel_latest = %version-%release
Provides: kernel-modules-kvm-%flavour = %version-%release
Provides: kernel-modules-kvm-%kversion-%flavour-%krelease = %version-%release
%endif
%if "%sub_flavour" == "def"
Provides: kernel-modules-eeepc-%flavour = %version-%release
Provides: kernel-modules-drbd83-%flavour = %version-%release
Provides: kernel-modules-igb-%flavour = %version-%release
Provides: kernel-modules-alsa = %version-%release
%endif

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
%ifarch aarch64
BuildRequires: u-boot-tools
%endif
Provides: kernel-modules-ipset-%flavour = %version-%release
Provides: kernel-modules-kvdo-%flavour = %version-%release
Provides: kernel-for-vm = %EVR
%if_enabled ccache
BuildRequires: ccache
%endif
%ifdef use_ccache
BuildRequires: ccache
%endif

# for check
%{?!_without_check:%{?!_disable_check:
BuildRequires: iproute2
BuildRequires: ltp >= 20210524-alt2
BuildRequires: kirk
BuildRequires: rpm-build-vm-run >= 1.64
BuildRequires: rtcheck
}}

%description
This package contains the Linux kernel %kernel_base_version that is used to boot and run
your system.

Most hardware drivers for this kernel are built as modules.  Some of
these drivers are built separately from the kernel; they are available
in separate packages (kernel-modules-*-%flavour).

%if "%sub_flavour" != "vm"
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

%package -n kernel-modules-drm-nouveau-%flavour
Summary: The Direct Rendering Infrastructure modules for NVIDIA cards
Group: System/Kernel and hardware
Provides:  kernel-modules-drm-nouveau-%kversion-%flavour-%krelease = %version-%release
Conflicts: kernel-modules-drm-nouveau-%kversion-%flavour-%krelease < %version-%release
Conflicts: kernel-modules-drm-nouveau-%kversion-%flavour-%krelease > %version-%release
Requires: kernel-modules-drm-%kversion-%flavour-%krelease = %version-%release
Requires(pre,postun): kmod
Requires(pre,post,postun): %name = %EVR

%description -n kernel-modules-drm-nouveau-%flavour
The Direct Rendering Infrastructure, also known as the DRI, is a framework
for allowing direct access to graphics hardware in a safe and efficient
manner.  It includes changes to the X server, to several client libraries,
and to the kernel.  The first major use for the DRI is to create fast
OpenGL implementations.

These are modules for your ALT Linux system

%package -n kernel-modules-staging-%flavour
Summary:  Kernel modules under development
Group: System/Kernel and hardware
Provides:  kernel-modules-staging-%kversion-%flavour-%krelease = %version-%release
Conflicts: kernel-modules-staging-%kversion-%flavour-%krelease < %version-%release
Conflicts: kernel-modules-staging-%kversion-%flavour-%krelease > %version-%release
Requires: kernel-modules-drm-%kversion-%flavour-%krelease = %version-%release
Requires(pre,postun): kmod
Requires(pre,post,postun): %name = %EVR

%description -n kernel-modules-staging-%flavour
Drivers and filesystems that are not ready to be merged into the main
portion of the Linux kernel tree at this point in time for various
technical reasons.
%endif

%package -n kernel-headers-%flavour
Summary: Header files for the Linux kernel
Group: Development/Kernel
Requires: kernel-headers-common
AutoReqProv: nocpp
%if %is_main
Provides: kernel-headers = %version
Provides: kernel-headers-%kernel_latest = %version-%release
%endif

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
%if %is_main
Provides: kernel-headers-modules-%kernel_latest = %version-%release
%endif

%description -n kernel-headers-modules-%flavour
This package contains header files, Makefiles and other parts of the
Linux kernel build system which are needed to build kernel modules for
the Linux kernel package %name-%version-%release.

If you need to compile a third-party kernel module for the Linux
kernel package %name-%version-%release, install this package
and specify %kbuild_dir as the kernel source
directory.

%package -n kernel-doc-%flavour
Summary: Linux kernel %kversion-%flavour documentation
Group: System/Kernel and hardware
BuildArch: noarch

%description -n kernel-doc-%flavour
This package contains documentation files for ALT Linux
kernel-image-%flavour-* kernel packages.

The documentation files contained in this package may be different
from the similar files in upstream kernel distributions, because some
patches applied to the corresponding kernel packages may change things
in the kernel and update the documentation to reflect these changes.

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

%if "%base_flavour" == "rt"
# fix -rt suffix
rm -f localversion*
%endif

# this file should be usable both with make and sh (for broken modules
# which do not use the kernel makefile system)
echo 'export GCC_VERSION=%kgcc_version' > gcc_version.inc

subst 's/EXTRAVERSION[[:space:]]*=.*/EXTRAVERSION = %kernel_extra_version-%flavour-%krelease/g' Makefile
subst 's/CC.*$(CROSS_COMPILE)gcc/CC         := $(shell echo $${GCC_USE_CCACHE:+ccache}) gcc-%kgcc_version/g' Makefile

# get rid of unwanted files resulting from patch fuzz
find . -name "*.orig" -delete -or -name "*~" -delete

%ifarch %ix86
sed -Ei '/-flags/s/-j\S*//' scripts/Makefile.btf
%endif

c=.gear/signing-%flavour.pem
[ -s $c ] && cp $c certs/trusted.pem

%conf
banner build
export ARCH=%base_arch
KernelVer=%kversion-%flavour-%krelease
echo "Configuring Kernel $KernelVer"
%make_build mrproper
make -s kernelversion | grep -Fx '%kversion-%flavour-%krelease'

#configuration construction
CONFIGS="config config-%_target_cpu"
%if "%base_flavour" == "rt"
CONFIGS="$CONFIGS config-rt"
%endif
%if "%sub_flavour" == "pae"
CONFIGS="$CONFIGS config-pae"
%elif "%sub_flavour" == "kasan"
CONFIGS="$CONFIGS config-kasan"
%undefine _stripped_files_terminate_build
%elif "%sub_flavour" == "vm"
CONFIGS="$CONFIGS config-for-vm"
%endif
scripts/kconfig/merge_config.sh -m $CONFIGS

%make_build oldconfig

%build
export ARCH=%base_arch
export NPROCS=%__nprocs
export KBUILD_BUILD_USER=$(echo %buildhost | sed 's/[-.].*//')
export KBUILD_BUILD_HOST='%{?disttag}%{!?disttag:%buildhost}'
export KBUILD_BUILD_TIMESTAMP="$(LC_ALL=C date -ud @$SOURCE_DATE_EPOCH)"
KernelVer=%kversion-%flavour-%krelease
echo "Building Kernel $KernelVer"
make -s kernelrelease | grep -Fx '%kversion-%flavour-%krelease'
%make_build %make_target || {
	%make %make_target V=1
	exit 1
}
%make_build scripts_gdb
%ifarch ppc64le
eu-strip --remove-comment -o %image_path vmlinux
%endif
%make_build modules || {
	%make modules V=1
	exit 1
}
%ifarch aarch64 %arm
%if "%sub_flavour" != "vm"
%make_build dtbs
%endif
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
# (the vm flavour disables MEDIA_SUPPORT, so there is nothing to move)
%if "%sub_flavour" != "vm"
# rmi2-core deps
install -d %buildroot%modules_dir/kernel/drivers/media-core/
mv %buildroot%modules_dir/kernel/drivers/media/common/videobuf2/ %buildroot%modules_dir/kernel/drivers/media-core/
mv %buildroot%modules_dir/kernel/drivers/media/mc/ %buildroot%modules_dir/kernel/drivers/media-core/
mv %buildroot%modules_dir/kernel/drivers/media/v4l2-core/videodev.ko* %buildroot%modules_dir/kernel/drivers/media-core/
# other deps
mv %buildroot%modules_dir/kernel/drivers/media/rc/rc-core.ko* %buildroot%modules_dir/kernel/drivers/media-core/
mv %buildroot%modules_dir/kernel/drivers/media/dvb-core/dvb-core.ko* %buildroot%modules_dir/kernel/drivers/media-core/
mv %buildroot%modules_dir/kernel/drivers/media/radio/tea575x.ko* %buildroot%modules_dir/kernel/drivers/media-core/
%endif

%ifarch aarch64 %arm
%if "%sub_flavour" != "vm"
make dtbs_install INSTALL_DTBS_PATH=%buildroot/boot/devicetree/$KernelVer
%endif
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

%if %is_main
# install documentation
install -d %buildroot%_docdir/kernel-doc-%flavour-%version/
cp -a Documentation/* %buildroot%_docdir/kernel-doc-%flavour-%version/
%endif

%check
banner check
# First boot-test no matter have KVM or not.
# i586 TCG -cpu max is fake K7 without MP; init_amd_k7 WARN_ONCE on AP
# + panic_on_warn panics. Check is only on secondary CPUs — uniprocessor skip.
timeout 300 vm-run --loglevel=debug --append='earlycon oops=panic panic_on_warn=1' \
%ifarch %ix86
	--cpu=1 \
%endif
%if "%base_flavour" == "rt"
	--tcg --mem=1G --cpu=2 --qemu="-rtc clock=vm -icount 0,sleep=off" \
	'uname -a; rtcheck -v'
%else
	'uname -a'
%endif
# Longer LTP tests only if there is KVM (which is present on all main arches).
# ltp-alt-lists lags behind ltp, see .gear/ltp-runtest.py.
python3 .gear/ltp-runtest.py > kernel-alt-vm
# On top of the ltp-alt-lists skiplist:
# zram01 fills 3 devices with one 1K dd per write; spawning dd 75k times over
# the 9p root takes about an hour.
# lsm_list_modules02 does not know our LSM_ID_ALTHA (201) and TBROKs on it.
{ cat /usr/lib/ltp/skiplist-alt-vm; echo zram01; echo lsm_list_modules02; } > skiplist-alt-vm
%ifarch %ix86
# mmap22: MAP_DROPPABLE is 64-bit only and the test TBROKs on EOPNOTSUPP.
echo mmap22 >> skiplist-alt-vm
%endif
# With %%buildroot modules exposed (below) these tests really run instead of
# TCONFing, and ltp before 20260529 (p11 has 20220930) still expects pre-6.18
# behaviour from them: nested hmac, rfc7539 digest size, a TUN flag it does not
# know, and LOOP_CONFIGURE right after LOOP_CLR_FD (6.18 detaches the loop
# device lazily, so it gets EBUSY; newer ltp waits for the detach).
if [ "$(rpm -q --qf '%%{VERSION}' ltp)" -lt 20260529 ]; then
	printf '%%s\n' af_alg01 af_alg03 ioctl03 ioctl_loop02 ioctl_loop06 ioctl_loop07 >> skiplist-alt-vm
fi
# LTP looks for modules in /lib/modules/$(uname -r) and ignores MODPROBE_OPTIONS
# that vm-run sets, so bind the %%buildroot modules there.  uevent02/03 open
# /dev/net/tun and /dev/uinput, which exist only once their modules are loaded
# (no udev in the VM), so load them up front.  Tests without .needs_tmpdir
# create files in the testcases dir, which is not writable over 9p: overlay it.
rm -f ltp.json
# setsockopt11 fills nearly all free guest RAM on each pass and can time out on large VMs.
timeout 3600 vm-run --kvm=cond --maxmem=4096 --klog --append='altha=1 oops=panic panic_on_warn=1' \
	--modules='tun uinput evdev mousedev' --overlay=tmpfs:/usr/lib/ltp/testcases/bin \
	"mount --bind %buildroot/lib/modules /lib/modules;
	 kirk -f $PWD/kernel-alt-vm -S $PWD/skiplist-alt-vm -o ltp.json"
# kirk exits 0 on TFAIL; no report if vm-run skipped the run for lack of KVM.
[ ! -e ltp.json ] || python3 .gear/ltp-report.py ltp.json

%if "%sub_flavour" == "vm"
%post
# The vm flavour is built without hibernation (CONFIG_HIBERNATION is unset).
# A leftover resume= boot option makes the initramfs hang at boot
# ("waiting for resume device"). Warn if one is still configured.
if grep -Eqw 'resume=[^[:space:]]+' /proc/cmdline 2>/dev/null ||
   grep -Eq '^[^#]*resume=' /etc/sysconfig/grub2 2>/dev/null; then
cat >&2 <<EOF
WARNING: %name has no hibernation support, but a 'resume=' option is set
in the boot configuration. With hibernation disabled the initramfs will
hang at boot ("waiting for resume device").
Fix: remove 'resume=...' from GRUB_CMDLINE_* in /etc/sysconfig/grub2 and
regenerate the bootloader config (update-grub), or add 'noresume' to the
kernel command line.
EOF
fi
%endif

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
%if "%sub_flavour" != "vm"
%exclude %modules_dir/kernel/drivers/accel/
%exclude %modules_dir/kernel/drivers/media/
%exclude %modules_dir/kernel/drivers/staging/
%exclude %modules_dir/kernel/drivers/gpu/
%exclude %modules_dir/kernel/drivers/usb/typec/altmodes/typec_displayport.ko*
%exclude %modules_dir/kernel/drivers/usb/typec/altmodes/typec_nvidia.ko*
%ifarch aarch64
%exclude %modules_dir/kernel/drivers/phy/qualcomm/phy-qcom-qmp-combo.ko*
%exclude %modules_dir/kernel/drivers/soc/qcom/pmic_glink_altmode.ko*
%exclude %modules_dir/kernel/drivers/usb/typec/tcpm/qcom/qcom_pmic_tcpm.ko*
%exclude %modules_dir/kernel/drivers/leds/flash/leds-qcom-flash.ko*
%endif
%ifarch armh aarch64
# usb_f_uvc now depends on drm causing "kernel image shouldn't require
# kernel modules" "sisyphus_check: check-kernel ERROR: kernel package.
%exclude %modules_dir/kernel/drivers/usb/gadget/function/usb_f_uvc.ko*
%endif
%endif
%ifarch aarch64 %arm
%if "%sub_flavour" != "vm"
/boot/devicetree/%kversion-%flavour-%krelease
%endif
%endif

%files -n kernel-headers-%flavour
%kheaders_dir

%files -n kernel-headers-modules-%flavour
%kbuild_dir
%old_kbuild_dir
%dir %modules_dir/
%modules_dir/build

%if %is_main
%files -n kernel-doc-%flavour
%doc %_docdir/kernel-doc-%flavour-%version
%endif

%if "%sub_flavour" != "vm"
%files -n kernel-modules-drm-%flavour
%modules_dir/kernel/drivers/gpu/
%modules_dir/kernel/drivers/accel/
%modules_dir/kernel/drivers/media/
%modules_dir/kernel/drivers/usb/typec/altmodes/typec_displayport.ko*
%modules_dir/kernel/drivers/usb/typec/altmodes/typec_nvidia.ko*
%ifarch aarch64
%modules_dir/kernel/drivers/phy/qualcomm/phy-qcom-qmp-combo.ko*
%modules_dir/kernel/drivers/soc/qcom/pmic_glink_altmode.ko*
%modules_dir/kernel/drivers/usb/typec/tcpm/qcom/qcom_pmic_tcpm.ko*
%modules_dir/kernel/drivers/leds/flash/leds-qcom-flash.ko*
%endif
%ifarch armh aarch64
%modules_dir/kernel/drivers/usb/gadget/function/usb_f_uvc.ko*
%endif
%exclude %modules_dir/kernel/drivers/gpu/drm/nouveau

%files -n kernel-modules-drm-nouveau-%flavour
%modules_dir/kernel/drivers/gpu/drm/nouveau

%files -n kernel-modules-staging-%flavour
%modules_dir/kernel/drivers/staging/
%endif

%files checkinstall

%changelog
* Thu Dec 24 2026 Anton Farygin <rider@altlinux.org> 6.18.71-alt1
- 6.18.70 -> 6.18.71

* Mon Dec 21 2026 Anton Farygin <rider@altlinux.org> 6.18.70-alt1
- 6.18.69 -> 6.18.70

* Sat Dec 19 2026 Anton Farygin <rider@altlinux.org> 6.18.69-alt1
- 6.18.68 -> 6.18.69

* Mon Dec 14 2026 Anton Farygin <rider@altlinux.org> 6.18.68-alt1
- 6.18.67 -> 6.18.68

* Sun Dec 06 2026 Anton Farygin <rider@altlinux.org> 6.18.67-alt1
- 6.18.66 -> 6.18.67
- enabled automatic kernel lockdown under UEFI Secure Boot
- disabled CONFIG_NET_SCH_QFQ (see #57934)
- built CONFIG_BRIDGE_NF_EBTABLES_LEGACY as a module

* Tue Dec 01 2026 Anton Farygin <rider@altlinux.org> 6.18.66-alt1
- 6.18.65 -> 6.18.66

* Mon Nov 23 2026 Anton Farygin <rider@altlinux.org> 6.18.65-alt1
- 6.18.64 -> 6.18.65

* Tue Nov 17 2026 Anton Farygin <rider@altlinux.org> 6.18.64-alt1
- 6.18.63 -> 6.18.64

* Wed Nov 11 2026 Anton Farygin <rider@altlinux.org> 6.18.63-alt1
- 6.18.62 -> 6.18.63

* Sat Nov 07 2026 Anton Farygin <rider@altlinux.org> 6.18.62-alt1
- 6.18.60 -> 6.18.62

* Fri Oct 30 2026 Anton Farygin <rider@altlinux.org> 6.18.60-alt1
- 6.18.59 -> 6.18.60

* Tue Oct 27 2026 Anton Farygin <rider@altlinux.org> 6.18.59-alt1
- 6.18.58 -> 6.18.59

* Wed Oct 21 2026 Anton Farygin <rider@altlinux.org> 6.18.58-alt1
- 6.18.57 -> 6.18.58

* Thu Oct 15 2026 Anton Farygin <rider@altlinux.org> 6.18.57-alt1
- 6.18.56 -> 6.18.57

* Mon Oct 12 2026 Anton Farygin <rider@altlinux.org> 6.18.56-alt1
- 6.18.55 -> 6.18.56

* Sat Oct 03 2026 Anton Farygin <rider@altlinux.org> 6.18.55-alt1
- 6.18.54 -> 6.18.55

* Sun Sep 27 2026 Anton Farygin <rider@altlinux.org> 6.18.54-alt1
- 6.18.53 -> 6.18.54

* Tue Sep 22 2026 Anton Farygin <rider@altlinux.org> 6.18.53-alt2
- spec: also skip ioctl_loop02 and ioctl_loop07 with ltp older than 20260529
  (LOOP_CONFIGURE gets EBUSY from the lazy loop detach in 6.18; p11 task #433825)

* Mon Sep 21 2026 Anton Farygin <rider@altlinux.org> 6.18.53-alt1
- 6.18.52 -> 6.18.53

* Thu Sep 17 2026 Anton Farygin <rider@altlinux.org> 6.18.52-alt2
- spec: build against the branch's own ltp: skip af_alg01, af_alg03, ioctl03
  and ioctl_loop06 when ltp is older than 20260529 (their expectations predate
  6.18; they used to TCONF before %%buildroot modules were exposed to the VM)

* Tue Sep 15 2026 Anton Farygin <rider@altlinux.org> 6.18.52-alt1
- 6.18.51 -> 6.18.52
- spec: added kernel-for-vm provides (closes: #60522)
- config: record the defaults oldconfig has been taking for ~500 options new
  since the config was last regenerated (no more "(NEW)"/EOF noise)
- config-for-vm: aarch64 was built without KVM: CONFIG_KVM=m is invalid on
  arm64 (bool) and oldconfig silently reset it; take KVM from config-<arch>
- config-for-vm: SATA_MOBILE_LPM_POLICY is an int, drop the "is not set" line

* Sat Sep 12 2026 Anton Farygin <rider@altlinux.org> 6.18.51-alt1
- 6.18.50 -> 6.18.51

* Tue Sep 08 2026 Anton Farygin <rider@altlinux.org> 6.18.50-alt1
- 6.18.49 -> 6.18.50
- spec: run LTP via kirk (runltp removed from ltp 20260529)
- spec: resolve kernel-alt-vm test list against ltp's own runtest files,
  expose buildroot modules to LTP inside the VM, fail only on TFAIL/TBROK
- spec: writable LTP testcases dir in the VM; skip lsm_list_modules02 (LSM_ID_ALTHA)
  and mmap22 on 32-bit

* Wed Sep 02 2026 Anton Farygin <rider@altlinux.org> 6.18.49-alt1
- 6.18.48 -> 6.18.49
- enabled ENA_ETHERNET module (Closes: #60315)

* Fri Aug 28 2026 Anton Farygin <rider@altlinux.org> 6.18.48-alt1
- 6.18.47 -> 6.18.48

* Thu Aug 27 2026 Anton Farygin <rider@altlinux.org> 6.18.47-alt1
- 6.18.46 -> 6.18.47

* Sun Aug 23 2026 Anton Farygin <rider@altlinux.org> 6.18.46-alt1
- 6.18.45 -> 6.18.46

* Thu Aug 20 2026 Anton Farygin <rider@altlinux.org> 6.18.45-alt1
- 6.18.44 -> 6.18.45

* Mon Aug 10 2026 Anton Farygin <rider@altlinux.org> 6.18.44-alt1
- 6.18.43 -> 6.18.44

* Fri Aug 07 2026 Anton Farygin <rider@altlinux.org> 6.18.43-alt1
- 6.18.42 -> 6.18.43
- fixes:
  + CVE-2026-64564 sctp: don't free the ASCONF's own transport in DEL-IP processing

* Mon Aug 03 2026 Anton Farygin <rider@altlinux.org> 6.18.42-alt1
- 6.18.41 -> 6.18.42

* Thu Jul 30 2026 Anton Farygin <rider@altlinux.org> 6.18.41-alt1
- 6.18.40 -> 6.18.41

* Sat Jul 25 2026 Anton Farygin <rider@altlinux.org> 6.18.40-alt1
- 6.18.39 -> 6.18.40

* Mon Jul 20 2026 Anton Farygin <rider@altlinux.org> 6.18.39-alt1
- 6.18.38 -> 6.18.39

* Wed Jul 08 2026 Anton Farygin <rider@altlinux.org> 6.18.38-alt1
- 6.18.37 -> 6.18.38
- vm flavour: enabled MGLRU (multi-gen LRU)

* Sat Jun 27 2026 Anton Farygin <rider@altlinux.org> 6.18.37-alt1
- 6.18.36 -> 6.18.37

* Fri Jun 19 2026 Anton Farygin <rider@altlinux.org> 6.18.36-alt1
- 6.18.35 -> 6.18.36
- vm flavour tuning by Alexey Shabalin:
  + boot without initramfs (virtio-blk/scsi/console/rng built in)
  + throughput defaults: HZ_250, PREEMPT_NONE (runtime-switchable)
  + hardening: drop /dev/mem, /proc/kcore, hibernation; DMI via sysfs
  + confidential guest support (TDX/SEV/Arm CCA)
- spec: vm flavour no longer treated as main kernel
- spec: vm flavour has no hibernation; warn on install if a leftover
  resume= is set in /etc/sysconfig/grub2 (it hangs boot at "waiting for
  resume device")

* Tue Jun 09 2026 Anton Farygin <rider@altlinux.org> 6.18.35-alt1
- initial build for ALT Linux, based on 6.18.34-alt1 kernel config
