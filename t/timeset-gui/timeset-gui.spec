Name: timeset-gui
Version: 2.5
Release: alt1

Summary: Graphical interface for managing system date and time

License: GPL-3.0-or-later
Group: System/Configuration/Other
Url: https://github.com/abchk1234/timeset-gui
# Source-url: https://github.com/abchk1234/timeset-gui/archive/refs/tags/%version.tar.gz
Source: %name-%version.tar
Source1: %name-root

BuildArch: noarch
BuildRequires: rpm-build-python3 rpm-build-gir gettext-tools desktop-file-utils
# The typelib scanner detects the namespace but not gi.require_version.
Requires: typelib(Gtk) = 3.0
# External commands called by the Python application.
Requires: /usr/sbin/ntpdate /sbin/hwclock /sbin/pidof
# The timezone list is runtime data and cannot be detected from Python imports.
Requires: tzdata

%description
A GTK 3 graphical interface for viewing and managing the system date,
time, time zone, network time synchronization and hardware clock.
Administrative changes require root authentication through polkit.

%prep
%setup

%build
%make_build

%install
%makeinstall_std
# The build makefile is not runtime data; documentation is packaged below.
rm -rf %buildroot%_datadir/%name-%version %buildroot%_docdir/%name
install -Dm755 %SOURCE1 %buildroot%_bindir/%name-root
desktop-file-install --dir=%buildroot%_desktopdir \
    --set-key=Exec --set-value=%name-root \
    --remove-key=Encoding %buildroot%_desktopdir/%name.desktop
%find_lang %name

%check
desktop-file-validate %buildroot%_desktopdir/%name.desktop

%files -f %name.lang
%doc README.md COPYING Changelog
%_bindir/%name
%_bindir/%name-root
%_desktopdir/%name.desktop
%_iconsdir/%name-icon.png

%changelog
* Mon Nov 30 2026 Vitaly Lipatov <lav@altlinux.ru> 2.5-alt1
- initial build for Sisyphus (closes: #50010)

