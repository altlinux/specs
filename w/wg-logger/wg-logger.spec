Name: wg-logger
Version: 0.0.1
Release: alt1

ExcludeArch: %ix86

Summary: WireGuard peer activity logger

License: MIT
Group: Networking/Other
Url: https://github.com/livesense-inc/wg-logger

# Source-url: https://github.com/livesense-inc/wg-logger/archive/refs/tags/v%version.tar.gz
Source: %name-%version.tar
Source1: %name-development-%version.tar
Source2: %name.service

BuildRequires(pre): rpm-macros-golang
BuildRequires: rpm-build-golang
Requires: /usr/sbin/wg

%description
wg-logger polls WireGuard peer statistics and records handshakes, endpoint
changes and traffic counters as JSON for debugging and auditing. Friendly
peer names can be read from comments in the WireGuard configuration.

%prep
%setup -a1

%build
export GOPROXY=off GOSUMDB=off
LDFLAGS="-X main.version=%version -X main.gitcommit=release"
%gobuild -mod=vendor -o %name ./cmd

%install
install -Dpm755 %name %buildroot%_bindir/%name
install -Dpm600 configs/sample.conf %buildroot%_sysconfdir/%name.conf
sed -i -e 's|/var/tmp/wg-logger.db|%_logdir/%name/%name.db|' \
    -e 's|/usr/bin/wg|%_sbindir/wg|' \
    %buildroot%_sysconfdir/%name.conf
install -Dpm644 %SOURCE2 %buildroot%_unitdir/%name.service
install -dm750 %buildroot%_logdir/%name

%check
export GOPROXY=off GOSUMDB=off
%gotest -mod=vendor ./internal/...
./%name --version
./%name --config configs/sample.conf --config-dump

%files
%doc LICENSE README.md
%_bindir/%name
%config(noreplace) %attr(600,root,root) %_sysconfdir/%name.conf
%_unitdir/%name.service
%dir %attr(750,root,root) %_logdir/%name

%changelog
* Mon Nov 30 2026 Vitaly Lipatov <lav@altlinux.ru> 0.0.1-alt1
- initial build for Sisyphus (closes: #58851)

