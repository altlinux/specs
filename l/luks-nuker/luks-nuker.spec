%define _unpackaged_files_terminate_build 1
%define _stripped_files_terminate_build 1

Name: luks-nuker
Version: 0.2.0
Release: alt1

Summary: Add support to a password that nukes your cryptsetup.
License: GPL-3.0-or-later
Group: System/Base
URL: http://git.altlinux.org/people/ved/public/luks-nuker.git
VCS: git://git.altlinux.org/people/ved/public/luks-nuker.git

Source: %name-%version.tar
Patch0: transition-luks-nuker.patch

Requires: cryptsetup

BuildRequires: libblkid-devel
BuildRequires: libcrypt-devel

%description
Add support to a password that nukes your cryptsetup everywhere you want.

%prep
%setup
%patch0 -p1

%build
%make_build

%install
%makeinstall_std SBINDIR=%_sbindir SYSCONFDIR=%_sysconfdir

%files
%_sbindir/luks-nuker
%config(noreplace) %_sysconfdir/luks-nuker.conf
%doc README

%changelog
* Wed Dec 09 2026 Egor Shestakov <ved@altlinux.org> 0.2.0-alt1
- Deprecate luks-nuker modes (keep only redirect mode).
- Add a loaded directive support (does nothing here, yet).

* Mon Dec 07 2026 Egor Shestakov <ved@altlinux.org> 0.1.3-alt1
- Don't confirm nuking.

* Fri Dec 04 2026 Egor Shestakov <ved@altlinux.org> 0.1.2-alt1
- Fix a crash on the opening of logfile.

* Fri Dec 04 2026 Egor Shestakov <ved@altlinux.org> 0.1.1-alt1
- Don't echo the password.
- Add --echo flag support.
- Add --version flag support.

* Wed Jan 28 2026 Egor Shestakov <ved@altlinux.org> 0.1.0-alt1
- Initial build.
