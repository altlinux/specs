# The embedded WsgiDAV distribution has a separate upstream version.
%define wsgidav_version 4.3.0

Name: seafdav
Version: 13.0.30
Release: alt1

Summary: WebDAV access to Seafile libraries

License: MIT
Group: Networking/Other
URL: https://github.com/haiwen/seafdav
# Source-url: https://github.com/haiwen/seafdav/archive/refs/tags/v%version-server.tar.gz
Source: %name-%version.tar
Source1: seafdav.service
Source2: seafdav.conf
Patch0: seafdav-provider-before-validation.patch

# The unit needs the seafile group, check-config and /etc/seafile/.env;
# domain_controller.py imports seahub.settings from its private directory.
Requires: seafile-server seafile-seahub

BuildArch: noarch
BuildRequires(pre): rpm-macros-systemd
BuildRequires: rpm-build-python3 python3-module-setuptools python3-module-wheel python3-module-defusedxml python3-module-lxml python3(jinja2)

%allow_python3_import_path %_datadir/seafile-seahub

%description
WebDAV interface to Seafile libraries using the Seafile authentication and
object storage APIs.

%package -n python3-module-seafile-wsgidav
Summary: WsgiDAV with Seafile repository and authentication providers
# Test finding #241: try pyjson5/except json5 makes both imports optional
# to the dependency generator, but the CLI requires one JSON5 parser.
Requires: python3(json5)
# dc/seahub_db.py selects the mysql+pymysql SQLAlchemy driver by URL.
Requires: python3(pymysql)
Group: Development/Python3

%description -n python3-module-seafile-wsgidav
WebDAV implementation with Seafile repository and authentication providers.

%prep
%setup
%patch0 -p1

%build
%pyproject_build

%install
%pyproject_install
rm -f %buildroot%_prefix/CHANGELOG.md
rm -rf %buildroot%python3_sitelibdir/tests %buildroot%python3_sitelibdir/seafdav_tests
rm -rf %buildroot%python3_sitelibdir/wsgidav/samples
# Backends unrelated to Seafile require Windows APIs or an optional CouchDB.
rm -f %buildroot%python3_sitelibdir/wsgidav/dc/nt_dc.py
rm -f %buildroot%python3_sitelibdir/wsgidav/prop_man/couch_property_manager.py
rm -f %buildroot%python3_sitelibdir/wsgidav/server/sample_bogo_server.*
install -D -m 0644 %SOURCE1 %buildroot%_unitdir/seafdav.service
install -D -m 0640 %SOURCE2 %buildroot%_sysconfdir/seafile/seafdav.conf

%check
PYTHONPATH=. %__python3 -m unittest tests.test_util tests.test_lock_manager tests.test_property_manager

%post
%post_systemd_postponed seafdav.service

%preun
%preun_systemd seafdav.service

%files
%doc README.md LICENSE CHANGELOG.md
%_bindir/wsgidav
%_unitdir/seafdav.service
%config(noreplace) %attr(0640,root,seafile) %_sysconfdir/seafile/seafdav.conf

%files -n python3-module-seafile-wsgidav
%doc LICENSE
%python3_sitelibdir/wsgidav/
# Scope the version used by pyproject_distinfo to the embedded distribution.
%define version %wsgidav_version
%python3_sitelibdir/%{pyproject_distinfo wsgidav}
%undefine version

%changelog
* Sat Nov 28 2026 Vitaly Lipatov <lav@altlinux.ru> 13.0.30-alt1
- initial build for Sisyphus
