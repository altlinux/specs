%define _unpackaged_files_terminate_build 1
%define optflags_lto -fno-lto

%define manager_dir %_libexecdir/wazuh-manager
%define manager_home %_localstatedir/wazuh-manager
%define manager_logs %_logdir/wazuh-manager
%define manager_confdir %_sysconfdir/wazuh-manager
%define agent_dir %_libexecdir/wazuh-agent
%define agent_confdir %_sysconfdir/wazuh-agent
%define agent_logs %_logdir/wazuh-agent
%define agent_home %_localstatedir/wazuh-agent
ExcludeArch: %ix86

Name: wazuh
Version: 5.0.0
Release: alt1

Summary: Wazuh security monitoring suite
License: GPL-2.0-only AND AGPL-3.0-or-later
Group: Monitoring
Url: https://www.wazuh.com/
VCS: https://github.com/wazuh/wazuh

Source0: %name-%version.tar
Source1: %name-%version-vendor.tar
Source2: README.ALT
Source3: fix-rpath.sh
Source4: wazuh-agent.chroot

Patch0: wazuh-manager-%version-alt-buildroot.patch
Patch1: wazuh-manager-%version-alt-gcc16.patch
Patch2: wazuh-manager-%version-alt-cmake-deps.patch
Patch3: wazuh-manager-%version-alt-system-libs.patch
Patch4: wazuh-manager-%version-alt-agent.patch
Patch5: wazuh-manager-%version-alt-fhs.patch
Patch6: wazuh-manager-%version-alt-system-python.patch

BuildRequires: cmake gcc-c++ libstdc++-devel-static patchelf rpm-build-python3
BuildRequires: asio-devel bzlib-devel libaudit-devel libcjson-devel libcurl-devel
BuildRequires: libdb4.7-devel libdbus-devel libfast_float-devel
BuildRequires: libjemalloc-devel libllhttp-devel libmaxminddb-devel
BuildRequires: libminizip-devel libpcre2-devel libpugixml-devel
BuildRequires: libre2-devel librpm-devel libsimdjson-devel
BuildRequires: libspdlog-devel libsqlite3-devel libyaml-cpp-devel
BuildRequires: libyaml-devel libzstd-devel
BuildRequires: moodycamel-concurrentqueue-devel nlohmann-json-devel
BuildRequires: python3-module-anyio python3-module-asyncinotify python3-module-cachetools
BuildRequires: python3-module-connexion python3-module-content-size-limit-asgi
BuildRequires: python3-module-cryptography python3-module-dateutil python3-module-defusedxml
BuildRequires: python3-module-httpx python3-module-jsonschema python3-module-jwt
BuildRequires: python3-module-opensearch-py python3-module-psutil python3-module-python-json-logger
BuildRequires: python3-module-regex python3-module-six python3-module-sqlalchemy
BuildRequires: python3-module-starlette python3-module-uvicorn python3-module-uvloop
BuildRequires: python3-module-werkzeug python3-module-yaml

# Scan the manager's modules for system dependencies without exporting "api".
%add_python_compile_exclude %agent_dir
%add_python3_path %manager_dir/framework
%add_python3_self_prov_path %buildroot%manager_dir/framework
%add_findprov_skiplist %manager_dir/framework/*

# lib.req expands $ORIGIN against the symlink's directory without /proc.
# The actual binaries in %_libexecdir are already checked.
%add_findreq_skiplist %_sbindir/wazuh-manager-keystore %_sbindir/wazuh-agent-auth %_sbindir/verify-agent-conf

# The agent's timezone hook also works without chrooted.
%add_findreq_skiplist %_sysconfdir/chroot.d/wazuh-agent.*

%description
Wazuh provides security monitoring through a manager and endpoint agents.
This source package builds both components.

%package manager
Summary: Wazuh security monitoring manager
Group: Monitoring
# The resolver calls the manager's native tools during installation.
Requires(post): /proc /usr/sbin/systemd-tmpfiles
Requires(post): /usr/bin/python3 python3-module-cryptography python3-module-yaml
# The API imports uvicorn only in its main block, which python3.req skips.
Requires: python3-module-uvicorn

%description manager
Wazuh provides log analysis, file integrity monitoring, intrusion detection,
and policy and compliance monitoring. This package contains the manager,
its REST API and the cluster daemon.

%package agent
Summary: Wazuh security monitoring agent
Group: Monitoring
Requires(post): /usr/sbin/systemd-tmpfiles
# Cloud integrations use optional Python modules.
AutoReqProv: yes, nopython3

%description agent
The Wazuh endpoint agent collects logs, monitors file integrity and sends
security events to a Wazuh manager.

%prep
%setup -q -b1
%autopatch -p1
cp -p %SOURCE2 README.ALT
test ! -e src/external/cpython

# Adjust installed paths in the manager's scripts, messages and API specification.
sed -i -e 's|/var/wazuh-manager/bin/|%_sbindir/|g' \
       -e 's|/var/wazuh-manager|%manager_home|g' \
    src/init/credentials/wazuh-manager-resolve-credentials.py \
    api/api/controllers/agent_controller.py api/api/spec/spec.yaml \
    framework/wazuh/core/configuration.py framework/wazuh/core/exception.py \
    framework/wazuh/core/cluster/dapi/dapi.py

%build
export CFLAGS="%optflags"
export CXXFLAGS="$CFLAGS"
export LDFLAGS="-fno-lto -Wl,-z,relro -Wl,-z,now"

# Both targets build in src/build and the installer expects the same path.
%make_build -C src TARGET=manager INSTALLDIR=%manager_dir manager
mv src/build src/build-manager

%make_build -C src TARGET=agent INSTALLDIR=%agent_dir build
mv src/build src/build-agent

%install
manager=%buildroot%manager_dir
agent=%buildroot%agent_dir
conf=%buildroot%manager_confdir
install -d %buildroot%_unitdir %buildroot%_tmpfilesdir %buildroot%_sbindir %buildroot%_logdir \
    %buildroot%manager_home %buildroot%agent_home %buildroot%agent_confdir \
    %buildroot%_datadir/wazuh-{agent,manager}

# Use a generic ALT profile regardless of the build host's branding.
cat > etc/preloaded-vars.conf <<'EOF'
DIST_NAME=altlinux
DIST_VER=0
DIST_SUBVER=0
USER_CLEANINSTALL=y
USER_REGISTER_SERVICE=n
USER_RESOLVE_CREDENTIALS=n
USER_PACKAGE_BUILD=yes
EOF

stage_wazuh() {
    ln -sfT "build-$1" src/build
    USER_INSTALL_TYPE="$1" USER_DIR="%buildroot$2" ./install.sh binary-install </dev/null
    install -m 0644 "src/init/templates/wazuh-$1.service" %buildroot%_unitdir/
}

USER_AGENT_MANAGER_IP=MANAGER_IP stage_wazuh agent %agent_dir

# Install the manager last so debugedit sees its generated sources in src/build.
WAZUH_MANAGER_CONF_DIR="$conf" stage_wazuh manager %manager_dir

# Keep Wazuh's own modules together, outside the system site-packages.
install -d "$manager/framework"
install_manager_modules() (
    cd "$1"
    find "$2" -type d \( -name test -o -name tests \) -prune -o \
        -type f -name '*.py' -exec cp --parents -t "$manager/framework" {} +
)
install_manager_modules framework wazuh
install_manager_modules api api
install -Dm0640 api/api/spec/spec.yaml "$manager/framework/api/spec/spec.yaml"
install -Dm0640 framework/wazuh/core/cluster/cluster.json "$manager/framework/wazuh/core/cluster/cluster.json"
install -d "$manager/framework/wazuh/rbac/default"
install -m0640 framework/wazuh/rbac/default/*.yaml "$manager/framework/wazuh/rbac/default/"

# Run in isolated mode even when called as root via a symlink in /usr/sbin.
install_manager_script() {
    cat > "$manager/bin/$2" <<'PYTHON'
#!%__python3 -IB
import os
import sys
from pathlib import Path
os.environ["OPENSSL_armcap"] = "0"
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "framework"))
PYTHON
    sed '1{/^#!/d;}' "$1" >> "$manager/bin/$2"
    chmod 0750 "$manager/bin/$2"
}
for cmd in agent_groups agent_upgrade cluster_control rbac_control; do
    install_manager_script "framework/scripts/$cmd.py" "$cmd"
done
install_manager_script framework/scripts/wazuh_manager_clusterd.py wazuh-manager-clusterd
install_manager_script api/scripts/wazuh_manager_apid.py wazuh-manager-apid

(cd tools/mitre && USER_PACKAGE_BUILD=yes PYTHONPATH="$manager/framework" \
    %__python3 -B mitredb.py -d "$manager/var/db/mitre.db")

# Wazuh opens logs, pidfiles and sockets relative to its working directory.
# Keep these names while placing their contents on the appropriate filesystems.
install_state() {
    name=wazuh-$1
    group=$2
    program=%buildroot%_libexecdir/$name
    state=%buildroot%_localstatedir/$name
    mv "$program"/{backup,queue,tmp,var} "$state/"
    mv "$program/logs" "%buildroot%_logdir/$name"
    mv "$program/VERSION.json" "%buildroot%_datadir/$name/"
    rmdir "$state/var/run" "$state/queue/sockets"
    install -d "%buildroot/run/$name"/{pid,sockets}
    ln -sr "%buildroot%_logdir/$name" "$state/logs"
    ln -sr "%buildroot/run/$name/pid" "$state/var/run"
    ln -sr "%buildroot/run/$name/sockets" "$state/queue/sockets"
    cat > "%buildroot%_tmpfilesdir/$name.conf" <<EOF
d /run/$name 0750 root $group -
d /run/$name/pid 0770 root $group -
d /run/$name/sockets 0770 $group $group -
EOF
}

install_state agent wazuh
install_state manager wazuh-manager
# Logcollector opens this file before the first active response.
echo 'f %agent_logs/active-responses.log 0660 wazuh wazuh -' >> %buildroot%_tmpfilesdir/wazuh-agent.conf

install -d "$conf/api" %buildroot%manager_home/api/configuration/security
install -m0660 api/api/configuration/api.yaml "$conf/api/"
mv "$manager/data/tzdb" "$conf/wazuh-manager.schema.json" %buildroot%_datadir/wazuh-manager/
mv "$manager/data" %buildroot%manager_home/
mv "$agent/ruleset" %buildroot%agent_home/queue/syscollector/norm_config.json \
    %buildroot%_datadir/wazuh-agent/
mv "$agent"/etc/{ossec.conf,internal_options.conf,local_internal_options.conf,wpk_root.pem} \
    %buildroot%agent_confdir/
mv "$agent/etc" %buildroot%agent_home/
install -d %buildroot%agent_home/var/wodles/{aws,azure,gcloud}

for cmd in wazuh-control wazuh-agent-auth manage_agents; do
    ln -sr "$agent/bin/$cmd" %buildroot%_sbindir/
done
for cmd in wazuh-manager-{control,conf,certs,keystore,resolve-credentials} \
        verify-agent-conf agent_groups agent_upgrade cluster_control rbac_control; do
    ln -sr "$manager/bin/$cmd" %buildroot%_sbindir/
done

# Keep the installer's defaults but generate the cluster key on each host.
sed -E '/<cluster>/,/<\/cluster>/s|<key>[0-9a-f]{32}</key>|<key>@CLUSTER_KEY@</key>|' \
    "$conf/wazuh-manager.conf" > %buildroot%_datadir/wazuh-manager/wazuh-manager.conf.in
: > "$conf/wazuh-manager.conf"

touch %buildroot%manager_logs/{api.log,api.json,cluster.log}

# Populate the agent's localtime on the target host and on timezone updates.
rm -f %buildroot%agent_home/etc/TIMEZONE
install -m 0640 /dev/null %buildroot%agent_home/etc/localtime
hooks=%buildroot%_sysconfdir/chroot.d
install -d "$hooks"
sed 's|@AGENT_HOME@|%agent_home|g' %SOURCE4 > "$hooks/wazuh-agent.conf"
chmod 0750 "$hooks/wazuh-agent.conf"
ln -s wazuh-agent.conf "$hooks/wazuh-agent.all"

# Remove staging paths from generated files and ELF search paths.
grep -rIlFZ '%buildroot' %buildroot |
    xargs -0r sed -i 's|%buildroot||g'
find %buildroot -type f \( -perm /111 -o -name '*.so' -o -name '*.so.*' \) \
    -exec sh %SOURCE3 {} +

if grep -rFal -e '%buildroot' -e '/var/wazuh-manager' %buildroot; then
    echo 'Unexpected paths in the staged installation' >&2
    exit 1
fi

%check
manager=%buildroot%manager_dir
agent=%buildroot%agent_dir
for command in %buildroot%_sbindir/*; do
    test -x "$command"
done
for part in agent manager; do
    state=%buildroot%_localstatedir/wazuh-$part
    cmp VERSION.json %buildroot%_datadir/wazuh-$part/VERSION.json
    test -z "$(find "$state" -type f \( -perm /111 -o -name '*.so*' -o -name '*.py*' \) -print -quit)"
    test "$state/logs" -ef "%buildroot%_logdir/wazuh-$part"
    test "$state/var/run" -ef "%buildroot/run/wazuh-$part/pid"
    test "$state/queue/sockets" -ef "%buildroot/run/wazuh-$part/sockets"
done
config=%buildroot%agent_confdir/ossec.conf
grep -Fq '<endpoint>MANAGER_IP</endpoint>' "$config"
grep -Fq '<config-profile>altlinux</config-profile>' "$config"
grep -Fq '<location>%agent_logs/active-responses.log</location>' "$config"
test -f %buildroot%agent_logs/active-responses.log
for db in GeoLite2-ASN.mmdb GeoLite2-City.mmdb; do
    grep -Fq "%manager_home/data/mmdb/$db" %buildroot%manager_home/data/store/geo/mmdb/0
    test -s "%buildroot%manager_home/data/mmdb/$db"
done
grep -Fq 'ExecStart=%_sbindir/wazuh-control start' %buildroot%_unitdir/wazuh-agent.service
sh -n %buildroot%_sysconfdir/chroot.d/wazuh-agent.conf
test -x %buildroot%_sysconfdir/chroot.d/wazuh-agent.all
grep -Fq 'ExecStart=%_sbindir/wazuh-manager-control start' %buildroot%_unitdir/wazuh-manager.service

# Hasher may run rpmbuild without /proc/self/exe, which $ORIGIN needs.
WAZUH_AGENT_HOME=%buildroot%agent_home LD_LIBRARY_PATH="$agent/lib" "$agent/bin/wazuh-agentd" -V
export LD_LIBRARY_PATH="$manager/lib"
template=%buildroot%_datadir/wazuh-manager/wazuh-manager.conf.in
test "$(grep -Fc '<key>@CLUSTER_KEY@</key>' "$template")" = 1
sed 's/@CLUSTER_KEY@/0123456789abcdef0123456789abcdef/' "$template" > manager-test.conf
"$manager/bin/wazuh-manager-conf" -H %buildroot%manager_home --skip-file-checks validate \
    -f "$PWD/manager-test.conf"

test ! -e "$manager/framework/python"
test -z "$(find "$manager" \( -name '*.whl' -o -name '*.exe' -o -name 'libpython*.so*' \) -print -quit)"
test -s %buildroot%manager_home/var/db/mitre.db
"$manager/bin/wazuh-manager-resolve-credentials" --help >/dev/null
"%buildroot%_sbindir/rbac_control" --help >/dev/null
"$manager/bin/wazuh-manager-clusterd" -V
"$manager/bin/wazuh-manager-apid" -t -c %buildroot%manager_confdir/api/api.yaml
%__python3 -IB - %buildroot "$manager" <<'PYTHON'
import asyncio
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
root, manager = sys.argv[1:]
sys.path.insert(0, manager + '/framework')

# Load the packaged configuration without using the build host's /etc.
from api import constants
from wazuh.core import common, manager_conf
constants.CONFIG_FILE_PATH = root + constants.CONFIG_FILE_PATH
constants.SECURITY_CONFIG_PATH = root + constants.SECURITY_CONFIG_PATH
common.MANAGER_CONF_SCHEMA = root + common.MANAGER_CONF_SCHEMA
common.MANAGER_CONF = str(Path('manager-test.conf').resolve())
common.WAZUH_PATH = root + '%manager_home'
assert Path(constants.CONFIG_FILE_PATH).is_file()
assert manager_conf.schema()
assert Path(manager_conf.cli_path()).is_file()
from api import configuration, signals, uri_parser
from api.middlewares import SecureHeadersMiddleware
from starlette.responses import Response
from wazuh.core.cluster import master, worker
from wazuh.core.indexer.indexer import AsyncOpenSearch
import uvicorn, uvloop

def cache_generation():
    return common.token_cache_generation.value

with ProcessPoolExecutor(max_workers=1, mp_context=common.MP_CONTEXT) as pool:
    before = pool.submit(cache_generation).result(timeout=10)
    common.token_cache_generation.value += 1
    assert pool.submit(cache_generation).result(timeout=10) == before + 1

async def respond(request):
    return Response(headers={'Server': 'test'})

response = asyncio.run(SecureHeadersMiddleware(None).dispatch(None, respond))
assert response.headers['Server'] == 'Wazuh'
assert response.headers['Content-Security-Policy'] == "default-src 'none'; frame-ancestors 'none'"
assert response.headers['X-Frame-Options'] == 'deny'
assert response.headers['Strict-Transport-Security'] == 'max-age=63072000; includeSubdomains'
assert response.headers['X-XSS-Protection'] == '0'
assert response.headers['X-Content-Type-Options'] == 'nosniff'
assert response.headers['Referrer-Policy'] == 'no-referrer, strict-origin-when-cross-origin'
assert response.headers['Cache-Control'] == 'no-store'
PYTHON

%pre manager
getent group wazuh-manager >/dev/null || groupadd -r wazuh-manager || exit 1
getent passwd wazuh-manager >/dev/null ||
    useradd -r -M -g wazuh-manager -d %manager_home -s /sbin/nologin wazuh-manager || exit 1

%post manager
%tmpfiles_create wazuh-manager.conf
conf=%manager_confdir/wazuh-manager.conf
if [ ! -e "$conf" ] && [ ! -L "$conf" ]; then
    # The service can write to its config directory. Stage the file in /etc.
    tmp=$(mktemp %_sysconfdir/.wazuh-manager.XXXXXXXX) || exit 1
    trap 'rm -f -- "$tmp"' EXIT
    key=$(od -An -N16 -tx1 /dev/urandom | tr -d ' \n')
    [ "${#key}" -eq 32 ] || exit 1
    echo "s/@CLUSTER_KEY@/$key/" | sed -f - %_datadir/wazuh-manager/wazuh-manager.conf.in > "$tmp" &&
        chown root:wazuh-manager "$tmp" && chmod 0660 "$tmp" &&
        mv -nT "$tmp" "$conf" || exit 1
fi
if [ "$1" -eq 1 ]; then
    %_sbindir/wazuh-manager-resolve-credentials --install -H %manager_home || exit 1
fi
%post_systemd_postponed wazuh-manager.service

%preun manager
%preun_systemd wazuh-manager.service

%pre agent
getent group wazuh >/dev/null || groupadd -r wazuh || exit 1
getent passwd wazuh >/dev/null ||
    useradd -r -M -g wazuh -d %agent_home -s /sbin/nologin wazuh || exit 1

%post agent
%tmpfiles_create wazuh-agent.conf
%_sysconfdir/chroot.d/wazuh-agent.conf || exit 1
%post_systemd_postponed wazuh-agent.service

%preun agent
%preun_systemd wazuh-agent.service

%files manager
%doc README.ALT LICENSE src/engine/LICENSE-engine src/engine/COPYING-engine THIRD-PARTY-NOTICES
%_unitdir/wazuh-manager.service
%_tmpfilesdir/wazuh-manager.conf
%_sbindir/wazuh-manager-*
%_sbindir/verify-agent-conf
%_sbindir/agent_*
%_sbindir/*_control
%dir %_datadir/wazuh-manager
%_datadir/wazuh-manager/wazuh-manager.conf.in

%defattr(0640,root,wazuh-manager,0750)
%dir %ghost /run/wazuh-manager
%dir %ghost %attr(0770,root,wazuh-manager) /run/wazuh-manager/pid
%dir %ghost %attr(0770,wazuh-manager,wazuh-manager) /run/wazuh-manager/sockets
%dir %attr(0770,root,wazuh-manager) %manager_confdir
%attr(0660,root,wazuh-manager) %ghost %config(noreplace) %manager_confdir/wazuh-manager.conf
%config(noreplace) %manager_confdir/wazuh-manager-internal-options.conf
%_datadir/wazuh-manager/wazuh-manager.schema.json
%dir %manager_confdir/certs
%dir %manager_confdir/indexer-plugins
%config(noreplace) %manager_confdir/indexer-plugins/metrics-*.json
%dir %attr(0770,root,wazuh-manager) %manager_confdir/shared

%dir %manager_home
%dir %manager_dir
%attr(0440,root,wazuh-manager) %_datadir/wazuh-manager/VERSION.json
%_datadir/wazuh-manager/tzdb
%dir %manager_home/api
%dir %attr(0770,root,wazuh-manager) %manager_confdir/api
%dir %manager_home/api/configuration
%attr(0660,root,wazuh-manager) %config(noreplace) %manager_confdir/api/api.yaml
%dir %attr(0770,root,wazuh-manager) %manager_home/api/configuration/security
%dir %manager_home/backup
%manager_dir/framework
%dir %manager_dir/lib
%attr(0750,root,wazuh-manager) %manager_dir/lib/*.so
%attr(0750,root,wazuh-manager) %manager_dir/lib/librocksdb.so.*
%dir %attr(1770,root,wazuh-manager) %manager_home/tmp
%dir %manager_home/var
%dir %manager_home/var/audit

%defattr(-,root,wazuh-manager,-)
%manager_home/logs
%manager_home/var/run
%manager_home/queue/sockets
%dir %manager_dir/bin
%manager_dir/bin/agent_*
%manager_dir/bin/*_control
%manager_dir/bin/verify-agent-conf
%manager_dir/bin/wazuh-manager-apid
%manager_dir/bin/wazuh-manager-certs
%manager_dir/bin/wazuh-manager-clusterd
%manager_dir/bin/wazuh-manager-conf
%manager_dir/bin/wazuh-manager-resolve-credentials
%attr(4710,root,wazuh-manager) %manager_dir/bin/wazuh-manager-service-control

%defattr(0750,root,root)
%manager_dir/bin/wazuh-manager-analysisd
%manager_dir/bin/wazuh-manager-authd
%manager_dir/bin/wazuh-manager-control
%manager_dir/bin/wazuh-manager-db
%manager_dir/bin/wazuh-manager-keystore
%manager_dir/bin/wazuh-manager-modulesd
%manager_dir/bin/wazuh-manager-remoted

%defattr(0660,root,wazuh-manager,0770)
%dir %manager_home/var/db
%manager_home/var/db/mitre.db
%dir %manager_home/var/download
%dir %manager_home/var/upgrade
%dir %manager_home/data/mmdb
%dir %manager_home/data/store/geo/mmdb

%defattr(0640,wazuh-manager,wazuh-manager,0750)
%dir %manager_confdir/outputs
%dir %manager_confdir/outputs/default
%config(noreplace) %manager_confdir/outputs/default/*.yml
%dir %manager_home/backup/db
%dir %manager_home/data
%dir %manager_home/data/kvdb-ioc
%config(noreplace) %manager_home/data/mmdb/*.mmdb
%dir %manager_home/data/ruleset
%dir %manager_logs/api
%dir %manager_logs/cluster
%dir %manager_logs/wazuh
%dir %manager_home/queue/authd
%dir %manager_home/queue/db
%dir %manager_home/queue/keystore

%defattr(0660,wazuh-manager,wazuh-manager,0770)
%config(noreplace) %manager_confdir/client.keys
%config(noreplace) %manager_confdir/shared/agent-template.conf
%dir %manager_confdir/shared/default
%config(noreplace) %manager_confdir/shared/default/agent.conf
%dir %manager_home/data/store
%dir %manager_home/data/store/*
%dir %manager_home/data/store/enrichment/*
%dir %manager_home/data/store/schema/*
%config(noreplace) %manager_home/data/store/*/*/0
%dir %manager_logs
%ghost %config(noreplace) %manager_logs/*.log
%ghost %config(noreplace) %manager_logs/*.json
%dir %manager_home/queue
%config(noreplace) %manager_home/queue/agents-timestamp
%dir %manager_home/queue/cluster
%dir %manager_home/queue/rids
%dir %manager_home/queue/tasks
%dir %manager_home/queue/vd
%dir %manager_home/var/multigroups

%files agent
%doc README.ALT LICENSE
%_unitdir/wazuh-agent.service
%_tmpfilesdir/wazuh-agent.conf
%_sbindir/wazuh-control
%_sbindir/wazuh-agent-auth
%_sbindir/manage_agents
%_sysconfdir/chroot.d/wazuh-agent.conf
%_sysconfdir/chroot.d/wazuh-agent.all

%defattr(-,root,wazuh,-)
%dir %ghost %attr(0750,root,wazuh) /run/wazuh-agent
%dir %ghost %attr(0770,root,wazuh) /run/wazuh-agent/pid
%dir %ghost %attr(0770,wazuh,wazuh) /run/wazuh-agent/sockets
%dir %attr(0750,root,wazuh) %agent_home
%dir %agent_dir
%dir %_datadir/wazuh-agent
%_datadir/wazuh-agent/VERSION.json
%_datadir/wazuh-agent/ruleset
%_datadir/wazuh-agent/norm_config.json
%agent_dir/active-response
%dir %agent_home/backup
%attr(-,root,root) %agent_dir/bin
%agent_dir/lib
%dir %agent_home/queue
%agent_home/tmp
%agent_dir/wodles

%dir %attr(0750,root,wazuh) %agent_confdir
%dir %attr(0770,wazuh,wazuh) %agent_home/etc
%attr(0640,root,wazuh) %ghost %agent_home/etc/localtime
%attr(0640,root,wazuh) %config(noreplace) %agent_confdir/ossec.conf
%config(noreplace) %agent_home/etc/client.keys
%config(noreplace) %agent_confdir/local_internal_options.conf
%agent_confdir/internal_options.conf
%agent_home/etc/shared
%agent_confdir/wpk_root.pem

%dir %agent_home/var
%dir %attr(0750,root,wazuh) %agent_home/var/audit
%agent_home/var/incoming
%agent_home/var/run
%agent_home/logs
%agent_home/queue/sockets
%agent_home/var/selinux
%agent_home/var/upgrade

%defattr(-,wazuh,wazuh,-)
%dir %agent_logs
%dir %agent_logs/wazuh
%ghost %config(noreplace) %agent_logs/*.log
%ghost %config(noreplace) %agent_logs/*.json
%agent_home/queue/agent_info
%agent_home/queue/diff
%agent_home/queue/fim
%agent_home/queue/logcollector
%agent_home/queue/rids
%agent_home/queue/sca
%dir %attr(0750,wazuh,wazuh) %agent_home/queue/syscollector
%agent_home/queue/syscollector/db
%agent_home/var/wodles

%changelog
* Tue Dec 15 2026 Anton Farygin <rider@altlinux.org> 5.0.0-alt1
- Initial build for ALT Linux.
