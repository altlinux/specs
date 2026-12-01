Name: samba_exporter
Version: 1.41.6
Release: alt1

Summary: Prometheus exporter for Samba file servers

License: Apache-2.0
Group: Monitoring
Url: https://github.com/imker25/samba_exporter

# Source-url: https://github.com/imker25/samba_exporter/archive/refs/tags/%version.tar.gz
Source: %name-%version.tar
Source1: %name-development-%version.tar
Source2: samba_exporter.service
Source3: samba_statusd.service
Source4: samba_exporter.sysusers.conf
Source5: start-statusd
Source6: README.ALT.md
Source7: README.ALT.ru.md

BuildRequires: golang
Requires: /usr/bin/smbstatus /usr/bin/pgrep

%description
A Prometheus exporter for Samba file server statistics. The privileged
samba_statusd helper collects smbstatus and process data and sends it over
local pipes to the unprivileged HTTP exporter listening on localhost:9922.

%prep
%setup -a1
cp -a vendor/samba_exporter src/tobi.backfrak.de/cmd/samba_exporter/vendor
cp -a vendor/samba_statusd src/tobi.backfrak.de/cmd/samba_statusd/vendor
cp %SOURCE6 %SOURCE7 .

%build
export CGO_ENABLED=0 GOTOOLCHAIN=local GOPROXY=off GOSUMDB=off GOWORK=off
export GOFLAGS='-mod=vendor -trimpath'
export GOCACHE="$PWD/.gocache"
for program in samba_exporter samba_statusd; do
    (cd src/tobi.backfrak.de/cmd/$program &&
        go build -ldflags '-X main.version=%version' -o "$OLDPWD/$program" .)
done

%check
export CGO_ENABLED=0 GOTOOLCHAIN=local GOPROXY=off GOSUMDB=off GOWORK=off
export GOFLAGS='-mod=vendor -trimpath'
export GOCACHE="$PWD/.gocache"
for program in samba_exporter samba_statusd; do
    ./$program -print-version
    (cd src/tobi.backfrak.de/cmd/$program && go test ./...)
done

%install
install -Dm0755 samba_exporter %buildroot%_bindir/samba_exporter
install -Dm0755 samba_statusd %buildroot%_bindir/samba_statusd
install -Dm0755 %SOURCE5 %buildroot%_libexecdir/%name/start-statusd
install -Dm0644 %SOURCE2 %buildroot%_unitdir/samba_exporter.service
install -Dm0644 %SOURCE3 %buildroot%_unitdir/samba_statusd.service
install -Dm0644 %SOURCE4 %buildroot%_sysusersdir/%name.conf
install -Dm0644 install/etc/default/samba_exporter %buildroot%_sysconfdir/default/samba_exporter
install -Dm0644 install/etc/default/samba_statusd %buildroot%_sysconfdir/default/samba_statusd

%post
%post_service samba_exporter
%post_service samba_statusd

%preun
%preun_service samba_exporter
%preun_service samba_statusd

%files
%doc LICENSE README.md README.ALT.md README.ALT.ru.md
%doc docs/UserDocs src/example/grafana/SambaService.json
%_bindir/samba_exporter
%_bindir/samba_statusd
%_libexecdir/%name/
%_unitdir/samba_exporter.service
%_unitdir/samba_statusd.service
%_sysusersdir/%name.conf
%config(noreplace) %_sysconfdir/default/samba_exporter
%config(noreplace) %_sysconfdir/default/samba_statusd

%changelog
* Mon Nov 30 2026 Vitaly Lipatov <lav@altlinux.ru> 1.41.6-alt1
- initial build for Sisyphus (closes: #56898)

