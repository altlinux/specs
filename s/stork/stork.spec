%global _unpackaged_files_terminate_build 1

Name: stork
Version: 2.7.0
Release: alt1
Summary: Monitoring and management dashboard for ISC Kea DHCP and BIND 9
License: MPL-2.0
Group: Monitoring
Url: https://stork.isc.org
Vcs: https://gitlab.isc.org/isc-projects/stork.git
Source0: %name-%version.tar
Source1: %name-%version-vendor.tar
Source2: stork-server.sysusers
Source3: stork-agent.sysusers
Patch0: %name-%version-alt-packaging.patch

ExclusiveArch: %go_arches
ExcludeArch: %ix86
BuildRequires(pre): rpm-build-golang
BuildRequires(pre): rpm-macros-systemd
BuildRequires: golang python3-module-sphinx python3-module-sphinx_rtd_theme

%description
Stork is a monitoring and management dashboard for ISC Kea DHCP and BIND 9.
It is a centralised front end to the daemons monitored by Stork agents.
Typically a single Stork server is deployed in a network; an agent is
installed on every machine that runs Kea or BIND 9.

%package server
Summary: ISC Stork Server
Group: Monitoring
Requires(pre): /usr/sbin/systemd-sysusers

%description server
ISC Stork Server is a centralised front end to the daemons monitored by
Stork agents: it collects data from the agents, stores it in a PostgreSQL
database and serves a web UI and a REST API.

The server needs a PostgreSQL database. Run "%_sbindir/service postgresql
start" and create the database with "stork-tool db-create --db-name stork
--db-user stork". Set STORK_DATABASE_PASSWORD in /etc/stork/server.env
to the generated password before starting %name-server.

%package agent
Summary: ISC Stork Agent
Group: Monitoring
Requires(pre): /usr/sbin/systemd-sysusers

%description agent
ISC Stork Agent monitors ISC Kea and ISC BIND 9 processes. It is typically
installed on every machine in a network that runs Kea or BIND 9, and reports
to a single Stork Server.

%prep
%setup -q -a 1
%patch -P 0 -p1

%build
install -D doc/user/no-hook.irst doc/user/hooks/dummy/index.rst
install -D doc/user/no-hook.irst doc/user/man/hooks/dummy.8.rst
export SOURCE_DATE_EPOCH=${SOURCE_DATE_EPOCH:-$(stat -c %%Y backend/version.go)}
py3_sphinx-build -q -b man -D man_make_section_directory=0 -d doc/build/doctrees doc/user doc/build/man
py3_sphinx-build -q -b html -d doc/build/doctrees doc/user doc/build/html

cd backend
export GOFLAGS="-mod=vendor -buildvcs=false"
builddate=$(date -u -d "@$SOURCE_DATE_EPOCH" '+%%FT%%TZ')
for cmd in stork-server stork-agent stork-tool; do
    go build -trimpath -ldflags "-X isc.org/stork.BuildDate=$builddate" -o $cmd ./cmd/$cmd
done

%install
%__install -Dpm0755 backend/stork-server %buildroot%_bindir/stork-server
%__install -Dpm0755 backend/stork-agent %buildroot%_bindir/stork-agent
%__install -Dpm0755 backend/stork-tool %buildroot%_bindir/stork-tool

%__install -Dpm0644 etc/isc-stork-server.service %buildroot%_unitdir/%name-server.service
%__install -Dpm0644 etc/isc-stork-agent.service %buildroot%_unitdir/%name-agent.service

%__install -Dpm0600 etc/server.env %buildroot%_sysconfdir/%name/server.env
%__install -Dpm0644 etc/agent.env %buildroot%_sysconfdir/%name/agent.env
%__install -Dpm0644 etc/versions.json %buildroot%_sysconfdir/%name/versions.json

%__install -d %buildroot/usr/lib/%name-server/hooks %buildroot/usr/lib/%name-agent/hooks

%__install -d %buildroot%_datadir/%name/www
cp -a webui/dist/stork/browser/. %buildroot%_datadir/%name/www/
cp -a doc/build/html %buildroot%_datadir/%name/www/assets/arm
install -d %buildroot%_man8dir
install -pm0644 doc/build/man/stork-*.8 %buildroot%_man8dir/
install -Dpm0644 %SOURCE2 %buildroot%_sysusersdir/stork-server.conf
install -Dpm0644 %SOURCE3 %buildroot%_sysusersdir/stork-agent.conf

%__install -d %buildroot%_datadir/%name/examples/grafana
%__install -pm0644 grafana/*.json %buildroot%_datadir/%name/examples/grafana/
%__install -pm0644 etc/nginx-stork.conf %buildroot%_datadir/%name/examples/

# State directories: the agent keeps its certificates and the server token there, the
# server its hooks; ownership is set by rpm, so no install in the scriptlets.
%__install -d -m0700 %buildroot%_localstatedir/stork-server
%__install -d -m0700 %buildroot%_localstatedir/stork-agent

%pre server
%sysusers_create_package stork-server %SOURCE2

%post server
%post_service %name-server

%preun server
%preun_service %name-server

%pre agent
%sysusers_create_package stork-agent %SOURCE3

%post agent
%post_service %name-agent

%preun agent
%preun_service %name-agent

%check
for cmd in stork-agent stork-server stork-tool; do
    test "$(backend/$cmd --version)" = "%version"
done
test -s doc/build/html/index.html
test -s doc/build/html/install.html
backend/stork-agent register --help | grep -q 'default: 8381'

%files server
%doc LICENSE webui/dist/stork/3rdpartylicenses.txt
%_sysusersdir/stork-server.conf
%_man8dir/stork-server.8*
%_man8dir/stork-tool.8*
%_bindir/stork-server
%_bindir/stork-tool
%_unitdir/%name-server.service
%dir %_sysconfdir/%name
%config(noreplace) %_sysconfdir/%name/server.env
%config %_sysconfdir/%name/versions.json
%attr(0700,stork-server,stork-server) %dir %_localstatedir/stork-server
%dir /usr/lib/%name-server
%dir /usr/lib/%name-server/hooks
%_datadir/%name

%files agent
%doc LICENSE
%_sysusersdir/stork-agent.conf
%_man8dir/stork-agent.8*
%_bindir/stork-agent
%_unitdir/%name-agent.service
%dir %_sysconfdir/%name
%config(noreplace) %_sysconfdir/%name/agent.env
%attr(0700,stork-agent,stork-agent) %dir %_localstatedir/stork-agent
%dir /usr/lib/%name-agent
%dir /usr/lib/%name-agent/hooks

%changelog
* Wed Dec 23 2026 Anton Farygin <rider@altlinux.org> 2.7.0-alt1
- Update to v2.7.0.

* Fri Dec 04 2026 Anton Farygin <rider@altlinux.org> 2.6.0-alt2
- Fixed service setup, agent registration and 32-bit builds.
- Added manual pages, web documentation and license notices.

* Fri Dec 04 2026 Anton Farygin <rider@altlinux.org> 2.6.0-alt1
- Initial build for Sisyphus.
- Listen on dedicated ports: server 8380, agent 8381 (8080/8081 are
  webcache/tproxy in the IANA registry).
