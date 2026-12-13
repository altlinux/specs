# SPDX-License-Identifier: GPL-2.0-only
%define _unpackaged_files_terminate_build 1
%define _stripped_files_terminate_build 1
%set_verify_elf_method strict

Name: sbsigntools
Version: 0.9.5
Release: alt5
Summary: Signing utility for UEFI secure boot
License: GPL-3.0-or-later
Url: https://git.kernel.org/pub/scm/linux/kernel/git/jejb/sbsigntools.git
# Url(ccan): http://ccodearchive.net/
# Vcs(ccan): https://github.com/rustyrussell/ccan
Group: Development/Other

Source: %name-%version.tar
Patch0: %name-%version-alt.patch

ExcludeArch: ppc64le
BuildRequires: binutils-devel
BuildRequires: gnu-efi
BuildRequires: help2man
BuildRequires: libuuid-devel
BuildRequires: openssl
BuildRequires: openssl-devel

%description
Tools to add signatures to EFI binaries and drivers.

%prep
%setup
%patch0 -p1

%build
%define optflags_lto %nil
%add_optflags %(getconf LFS_CFLAGS)
%autoreconf
%configure
%make_build

%install
%makeinstall_std

%check
%make_build check || {
	cat tests/test-suite.log
	exit 1
}

%files
%doc README AUTHORS LICENSE.GPLv3 COPYING ChangeLog NEWS
%_bindir/sbattach
%_bindir/sbkeysync
%_bindir/sbsiglist
%_bindir/sbsign
%_bindir/sbvarsign
%_bindir/sbverify
%_man1dir/*.1*

%changelog
* Fri Nov 27 2026 Egor Ignatov <egori@altlinux.org> 0.9.5-alt5
- Fix FTBFS with gcc-16.

* Sat Apr 25 2026 Vitaly Chikunov <vt@altlinux.org> 0.9.5-alt4
- Fix FTBFS with binutils 2.46 and gnu-efi 4.0.4.

* Tue May 07 2024 Alexey Sheplyakov <asheplyakov@altlinux.org> 0.9.5-alt3
- NMU: support LoongArch 64-bit PE/COFF images.

* Thu Jun 22 2023 Vitaly Chikunov <vt@altlinux.org> 0.9.5-alt2
- Disable LTO build to fix gcc-13 false positive error.

* Tue Mar 21 2023 Vitaly Chikunov <vt@altlinux.org> 0.9.5-alt1
- Update to v0.9.5 (2023-03-19).

* Wed Oct 12 2022 Vitaly Chikunov <vt@altlinux.org> 0.9.4-alt2
- Update to v0.9.4-3-g25af2eb5 (2021-06-04).

* Sat Feb 13 2021 Vitaly Chikunov <vt@altlinux.org> 0.9.4-alt1
- First import of v0.9.4 (2020-06-11) + update (2020-08-12).
