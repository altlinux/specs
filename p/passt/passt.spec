%define _unpackaged_files_terminate_build 1

Name: passt
Version: 20261204
Release: alt1
Summary: User-mode networking daemons for virtual machines and namespaces
License: GPL-2.0-or-later AND BSD-3-Clause
Group: System/Configuration/Other
Vcs: https://passt.top/passt
Url: https://passt.top/
Source: %name-%version.tar

%description
passt implements a translation layer between a Layer-2 network interface and
native Layer-4 sockets (TCP, UDP, ICMP/ICMPv6 echo) on a host. It doesn't
require any capabilities or privileges, and it can be used as a simple
replacement for Slirp.

pasta (same binary as passt, different command) offers equivalent functionality,
for network namespaces: traffic is forwarded using a tap interface inside the
namespace, without the need to create further interfaces on the host, hence not
requiring any capabilities or privileges.

%prep
%setup

%build
# The Makefile creates symbolic links for pasta, but we need actual copies for
# SELinux file contexts to work as intended. Same with pasta.avx2 if present.
# Build twice, changing the version string, to avoid duplicate Build-IDs.
# CFLAGS=-g for usable debuginfo; passing %%optflags would override the -Ofast
# the Makefile sets for the avx2 build.
%define mkflags CPPFLAGS="-D_FILE_OFFSET_BITS=64" CFLAGS="-g"
%make_build %mkflags VERSION="%version-%release.%_arch-pasta"
mv -f passt pasta
# passt-repair and pesto are neither passt nor pasta: rebuild them in the second
# pass so they don't keep the pasta version string.
rm -f passt-repair pesto
%ifarch x86_64
mv -f passt.avx2 pasta.avx2
%make_build passt passt.avx2 passt-repair pesto %mkflags VERSION="%version-%release.%_arch"
%else
%make_build passt passt-repair pesto %mkflags VERSION="%version-%release.%_arch"
%endif

%install
# Already built (not as symbolic links), see above
touch pasta
%ifarch x86_64
touch pasta.avx2
%endif

%makeinstall_std prefix=%prefix
rm -rf %buildroot%_docdir/%name
%ifarch x86_64
ln -sr %buildroot%_mandir/man1/passt.1 %buildroot%_mandir/man1/passt.avx2.1
ln -sr %buildroot%_mandir/man1/pasta.1 %buildroot%_mandir/man1/pasta.avx2.1
%endif

%files
%doc LICENSES/*.txt
%doc README.plain.md 
%doc doc/demo.sh
%_bindir/passt
%_bindir/passt-repair
%_bindir/pasta
%_bindir/pesto
%_man1dir/passt.1*
%_man1dir/passt-repair.1*
%_man1dir/pasta.1*
%_man1dir/pesto.1*
%ifarch x86_64
%_bindir/passt.avx2
%_man1dir/passt.avx2.1*
%_bindir/pasta.avx2
%_man1dir/pasta.avx2.1*
%endif

%changelog
* Wed Dec 23 2026 Anton Farygin <rider@altlinux.org> 20261204-alt1
- 20261002 -> 20261204

* Sat Oct 10 2026 Anton Farygin <rider@altlinux.org> 20261002-alt1
- 20260728 -> 20261002

* Sat Aug 08 2026 Anton Farygin <rider@altlinux.org> 20260728-alt1
- 20260120 -> 20260728
- upstream replaced qrap with pesto: packaged accordingly.
- build with -g: debuginfo was built without debug sources.
- don't overwrite pasta.avx2 with passt.avx2: it made both share one Build-ID.
- build passt-repair and pesto with the plain version string, not the pasta one.
- build with -D_FILE_OFFSET_BITS=64 (non-LFS functions on 32-bit).
- Vcs: use https instead of the git:// protocol.

* Tue Mar 03 2026 Alexey Shabalin <shaba@altlinux.org> 20260120-alt1
- 2026_01_20.386b5f5.

* Mon Dec 08 2025 Alexey Shabalin <shaba@altlinux.org> 20251208-alt1
- 2025_12_08.e8b56a3.

* Mon Aug 11 2025 Alexey Shabalin <shaba@altlinux.org> 20250805-alt1
- 2025_08_05.309eefd.

* Tue Jun 17 2025 Alexey Shabalin <shaba@altlinux.org> 20250611-alt1
- 2025_06_11.0293c6f.

* Mon May 19 2025 Alexey Shabalin <shaba@altlinux.org> 20250512-alt1
- 2025_05_12.8ec1341.

* Wed Apr 02 2025 Alexey Shabalin <shaba@altlinux.org> 20250320-alt1
- 2025_03_20.32f6212.

* Thu Feb 13 2025 Alexey Shabalin <shaba@altlinux.org> 20250121-alt1
- 2025_01_21.4f2c8e7.

* Sun Dec 29 2024 Alexey Shabalin <shaba@altlinux.org> 20241211-alt1
- 2024_12_11.09478d5.

* Fri Dec 06 2024 Alexey Shabalin <shaba@altlinux.org> 20241127-alt1
- 2024_11_27.c0fbc7e.

* Mon Nov 25 2024 Alexey Shabalin <shaba@altlinux.org> 20241121-alt1
- 2024_11_21.238c69f.

* Fri Oct 25 2024 Alexey Shabalin <shaba@altlinux.org> 20240906-alt1
- 2024_09_06.6b38f07.

* Thu Aug 22 2024 Alexey Shabalin <shaba@altlinux.org> 20240821-alt1
- 2024_08_21.1d6142f.

* Thu Jul 04 2024 Alexey Shabalin <shaba@altlinux.org> 20240624-alt1
- 2024_06_24.1ee2eca (ALT#50822).

* Mon Apr 15 2024 Alexey Shabalin <shaba@altlinux.org> 20240405.g954589b-alt1
- Initial build.
