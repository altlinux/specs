%global _unpackaged_files_terminate_build 1

Name: crowdsec-firewall-bouncer
Version: 0.0.38
Release: alt1
Summary: CrowdSec firewall remediation component

License: MIT
Group: System/Servers
Url: https://github.com/crowdsecurity/cs-firewall-bouncer

# Source-url: https://github.com/crowdsecurity/cs-firewall-bouncer/archive/refs/tags/v%version.tar.gz
Source: %name-%version.tar
Source1: %name-development-%version.tar
Source2: README.ALT.md
Source3: README.ALT.ru.md

BuildRequires(pre): rpm-macros-golang
BuildRequires: rpm-build-golang

%description
CrowdSec firewall bouncer fetches decisions from the CrowdSec API and
blocks malicious IP addresses using nftables, iptables or ipset.
The default configuration uses nftables. The API key must be configured
before starting the service.

%prep
%setup -a 1
sed -i -e 's/${BACKEND}/nftables/' -e 's/${API_KEY}//' config/%name.yaml
sed -i -e 's|${BIN}|%_bindir/%name|g' \
    -e 's|${CFG}|%_sysconfdir/crowdsec/bouncers|g' config/%name.service
cp %SOURCE2 %SOURCE3 .

%build
export GOPROXY=off GOSUMDB=off GOTOOLCHAIN=local GOFLAGS=-mod=vendor
export CGO_ENABLED=0
go build -trimpath -ldflags '-X github.com/crowdsecurity/go-cs-lib/version.Version=v%version -X github.com/crowdsecurity/go-cs-lib/version.Tag=v%version' -o %name .

%check
export GOPROXY=off GOSUMDB=off GOTOOLCHAIN=local GOFLAGS=-mod=vendor
export CGO_ENABLED=0
go test ./...

%install
install -Dm755 %name %buildroot%_bindir/%name
install -Dm644 config/%name.service %buildroot%_unitdir/%name.service
install -Dm600 config/%name.yaml %buildroot%_sysconfdir/crowdsec/bouncers/%name.yaml

%post
%post_service %name

%preun
%preun_service %name

%files
%doc LICENSE README.md README.ALT.md README.ALT.ru.md
%_bindir/%name
%_unitdir/%name.service
%dir %_sysconfdir/crowdsec
%dir %attr(0700,root,root) %_sysconfdir/crowdsec/bouncers
%config(noreplace) %attr(0600,root,root) %_sysconfdir/crowdsec/bouncers/%name.yaml

%changelog
* Mon Nov 30 2026 Vitaly Lipatov <lav@altlinux.ru> 0.0.38-alt1
- initial build for Sisyphus (closes: #57189)

