# If you want to suggest changes, please send PR on
# https://altlinux.space/alt-atomic/appstream-data

%define _unpackaged_files_terminate_build 1

Name: appstream-data-atomic
Version: 20261230
Release: alt1

Summary: AppStream catalog for ALT Atomic operating system images
Group: System/Configuration/Packaging
License: GPL-3.0-or-later

URL: https://alt-atomic.org/
VCS: https://altlinux.space/alt-atomic/appstream-data.git

BuildArch: noarch

Source: %name-%version.tar

%description
%summary.

%prep
%setup

%install
install -Dm0644 components.xml %buildroot%_datadir/swcatalog/xml/alt-atomic.xml
install -Dm0644 all_components %buildroot%_datadir/atomic/official-images

%files
%_datadir/swcatalog/xml/alt-atomic.xml
%_datadir/atomic/official-images

%changelog
* Wed Dec 30 2026 Vladimir Romanov <rirusha@altlinux.org> 20261230-alt1
- Regular update.

* Sun Dec 27 2026 Vladimir Romanov <rirusha@altlinux.org> 20261227-alt1
- Initial build.
