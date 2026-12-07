Name: seafile-notification-server
Version: 13.0.25
Release: alt1

Summary: Seafile notification server

License: AGPL-3.0-or-later
Group: Networking/Other
URL: https://github.com/haiwen/seafile-server
Source: %name-%version.tar
Source1: %name-development-%version.tar
Source2: seafile-notification-server.service

BuildRequires(pre): rpm-macros-systemd
BuildRequires: golang

%description
Go notification server component for the Seafile file synchronization platform.

%prep
%setup
%setup -T -D -a 1

%build
GOPROXY=off GOSUMDB=off go build -mod=vendor -trimpath -buildvcs=false -o seafile-notification-server .

%install
install -D -m 0755 seafile-notification-server %buildroot%_bindir/seafile-notification-server
install -D -m 0644 %SOURCE2 %buildroot%_unitdir/seafile-notification-server.service

%post
%post_systemd_postponed seafile-notification-server.service

%preun
%preun_systemd seafile-notification-server.service

%files
%_unitdir/seafile-notification-server.service
%_bindir/seafile-notification-server

%changelog
* Sat Oct 31 2026 Vitaly Lipatov <lav@altlinux.ru> 13.0.25-alt1
- initial build for Sisyphus
