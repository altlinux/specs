Name: echo-server
Version: 0.3.7
Release: alt1

Summary: HTTP and WebSocket echo server for testing clients and proxies

License: MIT
Group: System/Servers
Url: https://github.com/jmalloc/echo-server
# Source-url: https://github.com/jmalloc/echo-server/archive/refs/tags/v%version.tar.gz
Source: %name-%version.tar
Source1: %name-development-%version.tar
Source2: %name.service
Source3: %name.sysconfig
Source4: README.ALT.md
Source5: README.ALT.ru.md

BuildRequires(pre): rpm-macros-golang
BuildRequires: rpm-build-golang

%description
A simple HTTP echo server with support for WebSockets and server-sent events.
It echoes request headers and bodies for testing HTTP proxies and clients.

%prep
%setup -a1
cp %SOURCE4 %SOURCE5 .

%build
export GOPROXY=off GOSUMDB=off GOTOOLCHAIN=local
go build -mod=vendor -trimpath -o %name ./cmd/echo-server

%install
install -D -m 0755 %name %buildroot%_bindir/%name
install -D -m 0644 %SOURCE2 %buildroot%_unitdir/%name.service
install -D -m 0644 %SOURCE3 %buildroot%_sysconfdir/sysconfig/%name

%check
export GOPROXY=off GOSUMDB=off GOTOOLCHAIN=local
go test -mod=vendor ./...

%post
%post_systemd %name

%preun
%preun_systemd %name

%files
%doc LICENSE README.md README.ALT.md README.ALT.ru.md
%_bindir/%name
%_unitdir/%name.service
%config(noreplace) %_sysconfdir/sysconfig/%name

%changelog
* Sun Dec 13 2026 Vitaly Lipatov <lav@altlinux.ru> 0.3.7-alt1
- initial build for ALT Sisyphus.

