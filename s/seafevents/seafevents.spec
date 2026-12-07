Name: seafevents
Version: 13.0.30
Release: alt1

Summary: Event and statistics service for Seafile

License: Apache-2.0
Group: Networking/Other
URL: https://github.com/haiwen/seafevents
# Source-url: https://github.com/haiwen/seafevents/archive/refs/tags/v%version-server.tar.gz
Source: %name-%version.tar
Patch0: seafevents-optional-imports.patch

Source2: seafevents.service
Source3: seafevents.conf
Source4: README.ALT

BuildArch: noarch
BuildRequires(pre): rpm-macros-systemd
# The server owns the seafile group and /usr/lib/seafile/check-config.
Requires: seafile-server
# Seahub lives in a private directory outside automatic Python module discovery.
Requires: seafile-seahub
BuildRequires: rpm-build-python3

# Optional Pro-only integrations and modules absent from Sisyphus.
# Optional features: metadata extraction, search backend and Alibaba Cloud scanner.
# LDAP sync is part of CE: retain automatic ldap requirements even when disabled.
%add_python3_req_skip elasticsearch exiftool aliyunsdkcore aliyunsdkcore.profile aliyunsdkgreen.request.extension aliyunsdkgreen.request.v20180509
# `tests/` contains upstream test-only imports.
%add_python3_req_skip pytest

%allow_python3_import_path %_datadir/seafile-seahub

%description
Seafevents is the event, statistics and notification service used by
Seafile Community Edition.
The Python module is installed in the system site-packages directory so
Seahub and Seafile event workers can import it directly.

%prep
%setup
%patch0 -p1

%install
mkdir -p %buildroot%python3_sitelibdir
cp -a . %buildroot%python3_sitelibdir/seafevents
rm -rv %buildroot%python3_sitelibdir/seafevents/tests \
    %buildroot%python3_sitelibdir/seafevents/.github \
    %buildroot%python3_sitelibdir/seafevents/requirements.txt \
    %buildroot%python3_sitelibdir/seafevents/test-requirements.txt \
    %buildroot%python3_sitelibdir/seafevents/LICENSE
# No runtime code loads mysql.sql; keep the reference schema with package data.
install -d %buildroot%_datadir/%name
mv %buildroot%python3_sitelibdir/seafevents/mysql.sql %buildroot%_datadir/%name/
cp %SOURCE4 README.ALT

install -D -m 0644 %SOURCE2 %buildroot%_unitdir/seafevents.service
install -D -m 0640 %SOURCE3 %buildroot%_sysconfdir/seafile/seafevents.conf

%check
# Import the installed modules without a database, Seahub settings or cloud SDKs.
PYTHONPATH=%buildroot%python3_sitelibdir %__python3 - <<'PYCODE'
import seafevents
import seafevents.background_tasks
from seafevents.content_scanner.thread_pool import ThreadPool, Worker

assert ThreadPool and Worker
PYCODE

%post
%post_systemd_postponed seafevents.service

%preun
%preun_systemd seafevents.service

%files
%doc LICENSE README.ALT
%_datadir/%name/
%_unitdir/seafevents.service
%config(noreplace) %attr(0640,root,seafile) %_sysconfdir/seafile/seafevents.conf
%python3_sitelibdir/seafevents/

%changelog
* Sat Nov 28 2026 Vitaly Lipatov <lav@altlinux.ru> 13.0.30-alt1
- initial build for Sisyphus
