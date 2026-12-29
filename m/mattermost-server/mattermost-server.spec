Name: mattermost-server
Version: 12.2.1
Release: alt2

Summary: Mattermost collaboration server
License: AGPL-3.0 and Apache-2.0
Group: Networking/Other
URL: https://mattermost.com/
VCS: https://github.com/mattermost/mattermost

Source: %name-%version.tar
Source1: go_vendor.tar
Source2: node_modules.tar
Source3: mattermost.service
Source4: mattermost.sysusers

Patch0: community-server.patch
Patch1: local-public-module.patch
Patch2: webapp-build-fixes.patch

ExcludeArch: %ix86

BuildRequires(pre): rpm-macros-systemd
BuildRequires(pre): rpm-macros-nodejs
BuildRequires: golang >= 1.27.5
BuildRequires: node
BuildRequires: npm
BuildRequires: node-sharp
BuildRequires: /proc

%description
Mattermost server and web application for team communication.
A PostgreSQL database is required for storing server data.

%prep
%setup -a1 -a2
%autopatch -p1

ln -s %nodejs_sitelib/sharp webapp/node_modules/sharp

%build
export npm_config_offline=true
(cd webapp && ./node_modules/.bin/patch-package && node -e 'require("sharp")')

npm --prefix webapp run build \
    --workspace platform/types \
    --workspace platform/client \
    --workspace platform/shared \
    --workspace platform/components \
    --workspace platform/mattermost-redux \
    --workspace channels

cd server
export GOTOOLCHAIN=local
export GOPROXY=off
export GOFLAGS='-mod=vendor -trimpath'

go build -tags production \
    -ldflags '-X github.com/mattermost/mattermost/server/public/model.BuildNumber=%version' \
    ./cmd/mattermost
go build -tags production ./cmd/mmctl
OUTPUT_CONFIG="$PWD/config.json" go run ./scripts/config_generator

%install
install -d %buildroot%_bindir %buildroot%_datadir/mattermost
install -pm0755 server/mattermost server/mmctl %buildroot%_bindir/
cp -a server/fonts server/templates server/i18n %buildroot%_datadir/mattermost/
cp -a webapp/channels/dist %buildroot%_datadir/mattermost/client

install -Dpm0640 server/config.json %buildroot%_sysconfdir/mattermost/config.json
ln -sr %buildroot%_sysconfdir/mattermost %buildroot%_datadir/mattermost/config
install -d %buildroot%_sharedstatedir/mattermost

install -Dpm0644 %SOURCE3 %buildroot%_unitdir/mattermost.service
install -Dpm0644 %SOURCE4 %buildroot%_sysusersdir/mattermost.conf

%pre
%sysusers_create_package mattermost %SOURCE4

%post
%post_service mattermost

%preun
%preun_service mattermost

%files
%doc LICENSE.txt NOTICE.txt README.md
%_bindir/mattermost
%_bindir/mmctl
%_datadir/mattermost
%_unitdir/mattermost.service
%_sysusersdir/mattermost.conf
%dir %attr(0750, mattermost, mattermost) %_sysconfdir/mattermost
%config(noreplace) %attr(0640, mattermost, mattermost) %_sysconfdir/mattermost/config.json
%dir %attr(0750, mattermost, mattermost) %_sharedstatedir/mattermost

%changelog
* Tue Dec 29 2026 Evgeniy Serov <scala@altlinux.org> 12.2.1-alt2
- Switched to default node and npm.

* Mon Dec 21 2026 Evgeniy Serov <scala@altlinux.org> 12.2.1-alt1
- Updated to 12.2.1.

* Thu Dec 17 2026 Evgeniy Serov <scala@altlinux.org> 12.2.0-alt1
- Updated to 12.2.0.
- Removed prebuilt native binaries from vendored dependencies.
- Used system sharp and TypeScript for the web application build.

* Tue Dec 01 2026 Evgeniy Serov <scala@altlinux.org> 12.1.1-alt1
- Initial build for Sisyphus.
