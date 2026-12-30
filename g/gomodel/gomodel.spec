Name: gomodel
Version: 0.2.15
Release: alt2

Summary: AI model gateway with virtual keys and usage limits

License: MIT
Group: Networking/WWW
URL: https://github.com/ENTERPILOT/GoModel
# Source-url: https://github.com/ENTERPILOT/GoModel/archive/refs/tags/v%version.tar.gz
Source: %name-%version.tar
Source1: %name-development-%version.tar

Source2: gomodel.service
Source3: gomodel.sysusers.conf
Source4: gomodel.environment
Source5: gomodel.config.yaml
Source6: README.ALT.md
Source7: README.ALT.ru.md
Patch: gomodel-loopback.patch

BuildRequires: golang npm rolldown node-lightningcss
BuildRequires(pre): rpm-macros-systemd

%description
GoModel provides an OpenAI-compatible gateway to model providers with
virtual API keys, budgets, request logging and a web dashboard.

%prep
%setup -a1
%patch -p1
ln -s ../../node_modules web/dashboard/node_modules
# Use the ALT-built native bundler instead of npm platform binaries.
rm -rf node_modules/rolldown
ln -s /usr/lib/node_modules/rolldown node_modules/rolldown
rm -rf node_modules/lightningcss
ln -s /usr/lib/node_modules/lightningcss node_modules/lightningcss

%build
export GOTOOLCHAIN=local
export GOFLAGS=-mod=vendor
cd web/dashboard
npm run build --offline
cd ../..
go build -trimpath -o gomodel ./cmd/gomodel

%install
install -D -m755 gomodel %buildroot%_bindir/gomodel

install -D -m644 %SOURCE2 %buildroot%_unitdir/gomodel.service
install -D -m644 %SOURCE3 %buildroot%_sysusersdir/gomodel.conf
install -D -m600 %SOURCE4 %buildroot%_sysconfdir/gomodel/environment
install -D -m640 %SOURCE5 %buildroot%_sysconfdir/gomodel/config.yaml
cp %SOURCE6 %SOURCE7 .

%pre
%sysusers_create_package gomodel %SOURCE3

%preun
%preun_systemd gomodel

%files
%doc LICENSE README.md README.ALT.md README.ALT.ru.md
%_unitdir/gomodel.service
%_sysusersdir/gomodel.conf
%dir %attr(0750,root,gomodel) %_sysconfdir/gomodel
%config(noreplace) %attr(0600,root,root) %_sysconfdir/gomodel/environment
%config(noreplace) %attr(0640,root,gomodel) %_sysconfdir/gomodel/config.yaml
%_bindir/gomodel

%changelog
* Wed Dec 30 2026 Vitaly Lipatov <lav@altlinux.ru> 0.2.15-alt2
- build with node-lightningcss instead of lightningcss

* Thu Dec 24 2026 Vitaly Lipatov <lav@altlinux.ru> 0.2.15-alt1
- initial build for Sisyphus.

