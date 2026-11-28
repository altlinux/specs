Name: systembus-notify
Version: 1.1
Release: alt1
License: MIT

Summary: Forward system bus notifications to the desktop

Group: System/Configuration/Other

Url: https://github.com/rfjakob/systembus-notify
Vcs: https://github.com/rfjakob/systembus-notify.git

# Source-url: https://github.com/rfjakob/systembus-notify/archive/refs/tags/v%version.tar.gz
Source: %name-%version.tar

BuildRequires: pkgconfig(libsystemd)

%description
A small daemon that receives notification signals on the system D-Bus
and forwards them to the desktop notification service on the user bus.

%prep
%setup

%build
%make_build CFLAGS="%optflags"

%install
install -Dpm0755 %name %buildroot%_bindir/%name
install -Dpm0644 %name.desktop %buildroot%_sysconfdir/xdg/autostart/%name.desktop

%files
%_bindir/%name
%_sysconfdir/xdg/autostart/%name.desktop

%changelog
* Sat Nov 28 2026 Kirill Unitsaev <fiersik@altlinux.org> 1.1-alt1
- initial build

