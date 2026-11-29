%define _unpackaged_files_terminate_build 1
%define tzdata_rel %(rpmquery --qf '%%{RELEASE}' tzdata 2>/dev/null | sed 's/^alt//')

Name: tzdata-zonetab-legacy
Version: %{get_version tzdata}
Release: alt2.%tzdata_rel

Summary: Deprecated timezone data for compatibility
License: GPLv2+
Group: System/Base
URL: https://www.iana.org/time-zones
VCS: https://github.com/eggert/tz.git

BuildArch: noarch

Requires: tzdata >= %{get_SVR tzdata}
BuildRequires: tzdata-source

%description
%summary.

%install
install -D -m 644 /usr/src/tzdata/zone.tab %buildroot%_datadir/zoneinfo/zone.tab

%files
%_datadir/zoneinfo/zone.tab

%changelog
* %(date "+%%a %%b %%d %%Y") %{?package_signer:%package_signer}%{!?package_signer:%packager} %version-%release
- Rebuild with the latest tzdata.

* Fri Nov 27 2026 David Sultaniiazov <x1z53@altlinux.org> 2026f-alt2.1
- Use macros for version and release.

* Tue Oct 13 2026 Vladimir Romanov <rirusha@altlinux.org> 2026e-alt2
- Bumped version to 2026e-alt2.

* Wed Sep 16 2026 Vladimir Romanov <rirusha@altlinux.org> 2024a-alt1
- Initial build.
