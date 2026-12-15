Name: hasher-unshare
Version: 0.0.3
Release: alt1

Summary: Rootless drop-in replacement for hasher-priv using user namespaces
License: GPLv2+
Group: Development/Other

Url: https://altlinux.space/alt-security/hasher-unshare
VCS: https://altlinux.space/alt-security/hasher-unshare.git

Source: %name-%version.tar

%define _libexecdir %_prefix/libexec

%ifarch aarch64
%define static_arch x86_64
BuildRequires: gcc-x86_64-linux-gnu
%endif
%ifarch x86_64
%define static_arch aarch64
BuildRequires: gcc-aarch64-linux-gnu
%endif

%ifarch aarch64 x86_64
%define static_helper_dir %_libexecdir/%name-static-%static_arch
# The cross compiler strips the foreign ELF at link time.
%brp_strip_none %static_helper_dir/hasher-chroot
%add_debuginfo_skiplist %static_helper_dir/hasher-chroot
%add_verify_elf_skiplist %static_helper_dir/hasher-chroot
%endif

%description
hasher-unshare is a drop-in replacement for hasher-priv that lets the hasher
build tool run inside rootless (unprivileged) containers, such as rootless
podman.

Instead of a privileged helper, it uses Linux user namespaces to provide the
separate rooter and builder identities that hasher expects and to build the
chroot. It exposes the same command interface (getconf, getugid, chrootuid),
so hasher works unchanged.

%ifarch aarch64 x86_64
%package static-%static_arch
Summary: Static %static_arch hasher-chroot for %_target_cpu environments under QEMU user mode
Group: Development/Other
Requires: %name = %version-%release

%description static-%static_arch
This package lets hasher in an emulated %_target_cpu environment use a
statically linked hasher-chroot that runs directly on the %static_arch host.
%endif

%prep
%setup

%build
%make_build CC=%__cc CFLAGS="%optflags"
%ifarch aarch64 x86_64
%make_build hasher-chroot.%static_arch CFLAGS="-O2"
%endif

%install
%makeinstall_std libexecdir=%_libexecdir
%ifarch aarch64 x86_64
install -Dm755 hasher-chroot.%static_arch %buildroot%static_helper_dir/hasher-chroot
for helper in chrootuid1.sh chrootuid2.sh getconf.sh getugid1.sh getugid2.sh; do
    ln -s ../%name/$helper %buildroot%static_helper_dir/$helper
done
%endif

%files
%doc README.md hasher.conf
%_libexecdir/hasher-unshare

%ifarch aarch64 x86_64
%files static-%static_arch
%static_helper_dir
%endif

%changelog
* Tue Dec 15 2026 Egor Ignatov <egori@altlinux.org> 0.0.3-alt1
- Drop the supplementary root group in hasher-chroot.
- Mount /dev/tty for non-interactive commands too.

* Sat Dec 05 2026 Egor Ignatov <egori@altlinux.org> 0.0.2-alt1
- Create namespaces and write UID/GID maps in hasher-chroot before starting
  chroot setup, without newuidmap or newgidmap.
- Move mounts, loopback configuration and chroot setup into the C helper.
- Allocate a controlling PTY for interactive hasher commands and forward TERM
  only when the PTY is enabled.
- Move the C sources to src/ and build and install the helper with make.
- Package a static x86_64 helper on aarch64 for QEMU user mode.
- Package a static aarch64 helper on x86_64 for QEMU user mode.

* Wed Jul 01 2026 Egor Ignatov <egori@altlinux.org> 0.0.1-alt1
- Initial build for ALT.
