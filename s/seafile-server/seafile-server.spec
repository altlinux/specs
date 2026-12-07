Name: seafile-server
Version: 13.0.30
Release: alt1

Summary: Seafile server core

# LICENSE.txt grants AGPLv3 only with its OpenSSL linking permission.
# Python bindings have a separate Apache-2.0 subpackage license.
License: AGPL-3.0-only WITH GPL-3.0-linking-source-exception
Group: Networking/Other
URL: https://github.com/haiwen/seafile-server
# Source-url: https://github.com/haiwen/seafile-server/archive/refs/tags/v%version-server.tar.gz
Source: %name-%version.tar
Source1: seafile.service
Source2: seafile.sysusers.conf
Source3: seafile.env
Source4: seafile.conf
Source5: ccnet.conf
Source6: check-config
Source7: seafile-gc
Source8: seafile-fsck
Source9: README.ALT
Source10: seafile.target
Patch0: %name-fix-mysql84-fsck.patch
Patch1: %name-libjwt3.patch
Patch2: %name-hiredis-include.patch
Patch3: %name-vala-generator-race.patch
Patch4: %name-search-charset.patch

BuildRequires(pre): rpm-macros-systemd
BuildRequires: autoconf-common
BuildRequires: intltool
BuildRequires: vala
BuildRequires: automake-common
BuildRequires: gcc-c++
BuildRequires: libsearpc-devel
BuildRequires: libsqlite3-devel
BuildRequires: zlib-devel
BuildRequires: glib2-devel
BuildRequires: libevent-devel
BuildRequires: libhiredis-devel
BuildRequires: libjwt-devel >= 3
BuildRequires: libwebsockets-devel
BuildRequires: libjansson-devel
BuildRequires: libarchive-devel
BuildRequires: libmysqlclient-devel
BuildRequires: libcurl-devel
BuildRequires: libuuid-devel
BuildRequires: libzstd-devel
BuildRequires: libargon2-devel
BuildRequires: libtool-common
BuildRequires: rpm-build-python3

%description
Core server components for the Seafile file synchronization platform.

%package -n python3-module-seafile-server
Summary: Python bindings for the Seafile server
License: Apache-2.0
# Client 9.x and server 13.x contain different implementations of seafile.rpcclient.
Conflicts: python3-module-seafile
# These mutually exclusive implementations install the same Python module paths.
%filter_from_provides /^python3(seafile)$/d
%filter_from_provides /^python3(seafile\.rpcclient)$/d
Group: Development/Python3

%description -n python3-module-seafile-server
Python RPC client and server API bindings for Seafile.

%prep
%setup
%patch0 -p1
%patch1 -p1
%patch2 -p1
%patch3 -p1
%patch4 -p1
# Regenerate all C objects and their header together using the system Vala.
rm -f lib/vala.stamp

%build
./autogen.sh
%configure --with-mysql=/usr/bin/mysql_config --disable-fuse --disable-httpserver PYTHON=%__python3
%make_build

# No offline native test suite: upstream Makefile.am files define no TESTS
# or check_PROGRAMS. tests/conftest.py has an autouse fixture connecting to
# live RPC services and creating database users; the Go storage tests belong
# to the separate fileserver package. Run the core service tests in Docker.

%install
%makeinstall_std
# This server has no public client SDK; development metadata pulls unrelated
# client headers/dependencies into the running service.
rm -rf %buildroot%_includedir/seafile %buildroot%_libdir/pkgconfig/libseafile.pc
install -D -m 0644 %SOURCE1 %buildroot%_unitdir/seafile.service
install -m 0644 %SOURCE10 %buildroot%_unitdir/seafile.target
install -D -m 0644 %SOURCE2 %buildroot%_sysusersdir/seafile-server.conf
install -D -m 0640 %SOURCE3 %buildroot%_sysconfdir/seafile/.env
install -m 0644 %SOURCE4 %buildroot%_sysconfdir/seafile/seafile.conf
install -m 0644 %SOURCE5 %buildroot%_sysconfdir/seafile/ccnet.conf
install -D -m 0755 %SOURCE6 %buildroot%_libexecdir/seafile/check-config
install -m 0755 %SOURCE7 %buildroot%_bindir/seafile-gc
install -m 0755 %SOURCE8 %buildroot%_bindir/seafile-fsck
sed -i -e 's|@LIBEXECDIR@|%_libexecdir|g' -e 's|@VERSION@|%version|g' \
    %buildroot%_unitdir/seafile.service \
    %buildroot%_bindir/seafile-gc %buildroot%_bindir/seafile-fsck
install -D -m 0644 %SOURCE9 %buildroot%_docdir/%name-%version/README.ALT
install -m 0644 LICENSE.txt %buildroot%_docdir/%name-%version/
mkdir -p %buildroot%_datadir/seafile/sql/mysql
install -m 0644 scripts/sql/mysql/*.sql %buildroot%_datadir/seafile/sql/mysql/
mkdir -p %buildroot%_var/lib/seafile/{ccnet,seafile-data} %buildroot%_logdir/seafile

%pre
%sysusers_create_package %name %SOURCE2

%post
%post_systemd_postponed seafile.service seafile.target

%preun
%preun_systemd seafile.service seafile.target

%files
%_unitdir/seafile.target
%_unitdir/seafile.service
%_sysusersdir/seafile-server.conf
%dir %attr(0750,root,seafile) %_sysconfdir/seafile
%config(noreplace) %attr(0640,root,seafile) %_sysconfdir/seafile/.env
%config(noreplace) %_sysconfdir/seafile/seafile.conf
%config(noreplace) %_sysconfdir/seafile/ccnet.conf
%_libexecdir/seafile/
%_bindir/seafile-gc
%_bindir/seafile-fsck
%_datadir/seafile/
%doc %_docdir/%name-%version/
%dir %attr(0711,seafile,seafile) %_var/lib/seafile
%dir %attr(0750,seafile,seafile) %_var/lib/seafile/ccnet
%dir %attr(0750,seafile,seafile) %_var/lib/seafile/seafile-data
%dir %attr(0750,seafile,seafile) %_logdir/seafile
%_bindir/seaf-server
%_bindir/seaf-fsck
%_bindir/seafserv-gc
%exclude %_bindir/parse_seahub_db.py
%exclude %_bindir/seafile-admin
%exclude %_bindir/seafile-controller

%files -n python3-module-seafile-server
%doc python/LICENSE.txt
%python3_sitelibdir/seafile/
%python3_sitelibdir/seaserv/

%changelog
* Sat Nov 28 2026 Vitaly Lipatov <lav@altlinux.ru> 13.0.30-alt1
- initial build for Sisyphus
