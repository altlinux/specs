%define _unpackaged_files_terminate_build 1
%def_without debug
%def_with libs
%def_with devel

%def_with server
%def_with mysql_router
%def_with mysql_shell
%def_disable static
%define mysqld_user mysql
%define mysqlrouter_user mysqlrouter
%define ROOT %_localstatedir/mysql
%define ROUTER_ROOT %_localstatedir/mysqlrouter

Name: MySQL
Version: 8.4.13.1
Release: alt1

Summary: A very fast and reliable SQL database engine
Summary(ru_RU.UTF-8): Очень быстрый и надежный SQL-сервер
Group: Databases
License: GPLv2 with Universal-FOSS-exception-1.0 and GPL-3.0-or-later with Bison-exception-2.2 and BSD-2-Clause and BSD-3-Clause and BSL-1.0 and Apache-2.0 and MIT and Zlib
Url: https://www.mysql.com/
VCS: https://github.com/mysql/mysql-server

Source: %name-%version.tar
# git for mysql-shell.tar https://github.com/mysql/mysql-shell
Source98: mysql-shell.tar
# boost is now bundled in extra/boost/boost_1_84_0
Source1: mysqld.init
Source2: mysql.logrotate
Source3: safe_mysqld
Source4: mysqld_wrapper
Source5: my.cnf
Source6: mysql.chroot.lib
Source7: mysql.chroot.conf
Source8: mysql.chroot.all
Source9: mysql_migrate
Source10: mysqld.sysconfig
Source14: README.ALT-ru_RU.UTF-8
Source16: mysql.control
Source17: mysqld-chroot.control

Source20: mysql.tmpfiles.d
Source21: mysqld.service
Source22: mysqld.service.d-user

Source25: client.cnf
Source26: server.cnf
Source27: mysql-clients.cnf
Source28: chroot.cnf
Source29: no-chroot.cnf
Source30: mysqlrouter.conf 

Patch0: mysql-%version.patch

# ALTLinux
Patch1: mysql-8.4.8-alt-chroot.patch
Patch2: mysql-8.4.8-alt-libdir.patch
Patch5: mysql-8.4.8-alt-load_defaults.patch
Patch7: mysql-8.4.8-alt-mysql_config-libs.patch
Patch9: mysql-8.4.8-alt-disable-run-libmysql_api_test.patch
Patch10: mysql-8.4.8-alt-disable-faster-TLS-model.patch
Patch11: mysql-8.4.8-alt-client.patch
Patch12: mysql-8.4.11-alt-allow-32bit.patch

# Patches for mysql-shell
Patch201: mysql-shell-8.4.8-alt-link-secret-store-login-path-with-ssl.patch
Patch202: mysql-shell-8.4.8-alt-fix-string-view-concatenation.patch
Patch203: mysql-shell-8.4.10-alt-fix-python-include-order.patch
Patch204: mysql-shell-8.4.10-alt-fix-protobuf-nodiscard.patch
Patch205: mysql-shell-8.4.10-alt-fix-convertutf-bounds.patch

Patch2000: mysql-8.4.8-alt-e2k.patch

# Automatically added by buildreq on Tue Nov 20 2018 (-bi)
# optimized out: cmake cmake-modules control elfutils glibc-kernheaders-generic glibc-kernheaders-x86 libcrypt-devel libsasl2-3 libstdc++-devel libtinfo-devel perl pkg-config python-base sh3 xz
BuildRequires: rpm-macros-cmake
BuildRequires: rpm-build-python3
BuildRequires: cmake ctest
BuildRequires: ccmake
BuildRequires: chrooted
BuildRequires: gcc-c++
BuildRequires: python3-dev
BuildRequires: libaio-devel
BuildRequires: libedit-devel
BuildRequires: libevent-devel
BuildRequires: liblz4-devel
BuildRequires: libncurses-devel
BuildRequires: libssl-devel
BuildRequires: zlib-devel
BuildRequires: libzstd-devel
BuildRequires: libsystemd-devel
BuildRequires: protobuf-compiler
BuildRequires: libprotobuf-lite-devel
BuildRequires: libcurl-devel
BuildRequires: libidn2-devel
BuildRequires: libicu-devel
%ifnarch aarch64
BuildRequires: libquadmath-devel
%endif
%if %(test -f /usr/include/rpc/rpc.h && echo 0 || echo 1)
BuildRequires: libtirpc-devel
BuildRequires: rpcgen
%endif

%if_with mysql_router
BuildRequires: libssh-devel
%endif

%if_with mysql_shell
BuildRequires: libantlr4-devel
%endif

%add_python3_lib_path %_libexecdir/mysqlsh/
%add_findprov_skiplist %_libexecdir/mysqlsh/**/*

%define soname 24

%global libmysqlclient_epoch 1

%package client
Summary: MySQL Client
Summary(ru_RU.UTF-8): Клиент MySQL
License: GPLv2 and BSD-2-Clause and MIT
Group: Databases
Provides: mysql-client = %EVR
Obsoletes: mysql-client < %EVR
Conflicts: mariadb-client

%package server
Summary: A very fast and reliable SQL database engine
Summary(ru_RU.UTF-8): Очень быстрый и надежный SQL-сервер
License: GPLv2 and GPL-3.0-or-later with Bison-exception-2.2 and BSD-2-Clause and BSD-3-Clause and BSL-1.0 and Apache-2.0 and MIT and Zlib
Group: Databases
Requires(pre): MySQL-client = %EVR
Requires(pre): shadow-utils, coreutils, glibc-locales
Requires(post,preun): chkconfig, chrooted, coreutils, findutils, grep, sed
Provides: mysql-server = %EVR MySQL = %EVR mysql = %EVR community-mysql = %EVR
Obsoletes: mysql-server < %EVR MySQL < %EVR mysql < %EVR
Conflicts: mariadb-server-control mariadb-common

%if_with server
%package server-perl
Summary: Perl utils for MySQL-server
Summary(ru_RU.UTF-8): Perl-утилиты для MySQL-server
License: GPLv2
Group: Databases
Requires: MySQL-server = %EVR, perl-DBD-mysql
%endif

%if_with mysql_router
%package router
Summary: MySQL Router
Summary(ru_RU.UTF-8): MySQL Router
License: GPLv2 and BSD-2-Clause
Group: Databases
Provides: mysql-router = %EVR
Obsoletes: mysql-router < %EVR
%endif

%if_with mysql_shell
%package shell
Summary: MySQL Shell
Summary(ru_RU.UTF-8): MySQL Shell
License: GPLv2 and MIT and Zlib
Group: Databases
Requires: python3-module-mysqlsh = %EVR
Provides: mysql-shell = %EVR
Obsoletes: mysql-shell < %EVR

%package -n python3-module-mysqlsh
Summary: MySQL Shell python package
License: GPLv2
Group: Databases
%endif

%package -n libmysqlclient%soname
Epoch: %{libmysqlclient_epoch}
Summary: Shared libraries for MySQL
Summary(ru_RU.UTF-8): Динамические библиотеки для MySQL
License: GPLv2 with Universal-FOSS-exception-1.0 and BSD-2-Clause and MIT
Group: System/Libraries
Provides: libMySQL = %EVR
Obsoletes: libMySQL < %EVR

%package -n libmysqlclient-devel
Epoch: %{libmysqlclient_epoch}
Summary: Development header files and libraries for MySQL
Summary(ru_RU.UTF-8): Интерфейс прикладного уровня для разработки программ с MySQL
License: GPLv2 with Universal-FOSS-exception-1.0 and BSD-2-Clause and MIT
Group: Development/C
Requires: libmysqlclient%soname = %EVR
Provides: MySQL-devel = %EVR mysql-devel = %EVR
Obsoletes: MySQL-devel < %EVR mysql-devel < %EVR
Provides: libMySQL-devel = %EVR
Obsoletes: libMySQL-devel < %EVR
Conflicts: libmariadb-devel
Provides: libmysqlclient-devel = %EVR
Obsoletes: libmysqlclient18-devel < %EVR
Obsoletes: libmysqlclient20-devel < %EVR
Obsoletes: libmysqlclient21-devel < %EVR

%package -n libmysqlclient-devel-static
Epoch: %{libmysqlclient_epoch}
Summary: Development static libraries for MySQL
Summary(ru_RU.UTF-8): Интерфейс прикладного уровня для разработки программ с MySQL
License: GPLv2 with Universal-FOSS-exception-1.0 and BSD-2-Clause and MIT
Group: Development/C
Requires: libmysqlclient-devel = %EVR
Provides: libMySQL-devel-static = %EVR
Obsoletes: libMySQL-devel-static < %EVR
Conflicts: libmariadb-devel-static
Obsoletes: libmysqlclient18-devel-static < %EVR
Obsoletes: libmysqlclient20-devel-static < %EVR
Obsoletes: libmysqlclient21-devel-static < %EVR

%define see_base For a description of MySQL see the base MySQL RPM or %url
%define see_base_ru Подробное описание смотрите в пакете MySQL или на %url

%description
MySQL is a true multi-user, multi-threaded SQL (Structured Query
Language) database server. MySQL is a client/server implementation
that consists of a server daemon (mysqld) and many different client
programs/libraries.

The main goals of MySQL are speed, robustness and ease of use.  MySQL
was originally developed because we needed a SQL server that could
handle very big databases with magnitude higher speed than what any
database vendor could offer to us. And since we did not need all the
features that made their server slow we made our own. We have now been
using MySQL since 1996 in a environment with more than 40 databases,
10,000 tables, of which more than 500 have more than 7 million
rows. This is about 200G of data.

The base upon which MySQL is built is a set of routines that have been
used in a highly demanding production environment for many
years. While MySQL is still in development, it already offers a rich
and highly useful function set.

This version allows to use transactions with BDB tables and extended
character set support. See the documentation for more information

%description -l ru_RU.UTF-8
MySQL - это многопользовательский, многопоточный SQL-сервер (SQL -
структурированный язык запросов) баз данных. MySQL построен по технологии
клиент/сервер и включает в себя сервер mysqld и набор различных клиентских
программ и библиотек разработчиков.

Козыри MySQL - скорость, надежность и простота использования. Разработка
MySQL ведется на основе программного кода, который используется в
критических промышленных приложениях уже в течение многих лет. Несмотря на
то, что MySQL только разрабатывается, он уже предоставляет богатый и очень
полезный набор функций.

Данная версия MySQL собрана с поддержкой транзакций и расширенной поддержкой
различных текстовых кодировок. См. документацию для более подробной информации.

%description server
MySQL is a true multi-user, multi-threaded SQL (Structured Query
Language) database server. MySQL is a client/server implementation
that consists of a server daemon (mysqld) and many different client
programs/libraries.

The main goals of MySQL are speed, robustness and ease of use.  MySQL
was originally developed because we needed a SQL server that could
handle very big databases with magnitude higher speed than what any
database vendor could offer to us. And since we did not need all the
features that made their server slow we made our own. We have now been
using MySQL since 1996 in a environment with more than 40 databases,
10,000 tables, of which more than 500 have more than 7 million
rows. This is about 200G of data.

The base upon which MySQL is built is a set of routines that have been
used in a highly demanding production environment for many
years. While MySQL is still in development, it already offers a rich
and highly useful function set.

This version allows to use transactions with BDB tables and extended
character set support. See the documentation for more information.

By default, MySQL server runs in safe chrooted environment with own uid and gid.

%if_with server
%description server-perl
MySQL is a true multi-user, multi-threaded SQL (Structured Query
Language) database server. MySQL is a client/server implementation
that consists of a server daemon (mysqld) and many different client
programs/libraries.
This package contents perl utils for MySQL-server.
%endif

%description server -l ru_RU.UTF-8
MySQL - это многопользовательский, многопоточный SQL-сервер (SQL -
структурированный язык запросов) баз данных. MySQL построен по технологии
клиент/сервер и включает в себя сервер mysqld и набор различных клиентских
программ и библиотек разработчиков.

Козыри MySQL - скорость, надежность и простота использования. Разработка
MySQL ведется на основе программного кода, который используется в
критических промышленных приложениях уже в течение многих лет. Несмотря на
то, что MySQL только разрабатывается, он уже предоставляет богатый и очень
полезный набор функций.

Данная версия MySQL собрана с поддержкой транзакций и расширенной поддержкой
различных текстовых кодировок. См. документацию для более подробной информации.

%description client
This package contains the standard MySQL clients.

%see_base

%description client -l ru_RU.UTF-8
Этот пакет содержит стандартные клиентские программы для SQL-сервера MySQL

%see_base_ru

%if_with mysql_router
%description router 
This package contains MySQL Router utility.

 MySQL Router is a building block for high availability (HA) solutions. It
simplifies application development by intelligently routing connections to
MySQL servers for increased performance and reliability.

 MySQL Router 8 fully supports MySQL 5.7 and MySQL 8, and it replaces the
MySQL Router 2.x series. If you currently use Router 2.0 or 2.1 then we
recommend upgrading your installation to MySQL Router 8.

%see_base

%description router -l ru_RU.UTF-8
Этот пакет содержит утилиту MySQL Router.

 MySQL Router является составной частью для построения отказоустойчивых решений
высокой доступности. Он упрощает разработку приложений осуществляя
перенаправление подключений к MySQL серверам для обеспечения большего
быстродействия и надежности.

 MySQL Router 8 полностью поддерживает MySQL 5.7 и MySQL 8, заменяя собой
линейку MySQL Router 2.x. Если Вы в настоящий момент используете Router 2.0 или
2.1, то рекомендуется переход на MySQL Router 8.

%see_base_ru
%endif

%if_with mysql_shell
%description shell
This is a release of MySQL Shell (part of MySQL Server), an interactive
JavaScript, Python and SQL console interface, supporting development and
administration for the MySQL Server. It provides built in scriptable APIs
that support the creation and management of MySQL InnoDB clusters,
as well as a modern fluent CRUD API for the MySQL Document Store.
Connections to MySQL server can use X Protocol or classic MySQL protocol.

The AdminAPI enables you to work with MySQL InnoDB cluster, providing
an integrated solution for high availability and scalability using
InnoDB based MySQL databases, without requiring advanced MySQL
expertise.

%see_base

%description -n python3-module-mysqlsh
Python module for MySQL Shell

%see_base
%endif

%description -n libmysqlclient%soname
This package contains the shared libraries (*.so*) which certain
languages and applications need to dynamically load and use MySQL.

%description -n libmysqlclient%soname -l ru_RU.UTF-8
Этот пакет содержит динамически загружаемые библиотеки (файлы *.so*),
требуемые для работы большинства клиентских приложений, взаимодействующих
с СУБД MySQL.

%description -n libmysqlclient-devel
This package contains the development header files and libraries
necessary to develop MySQL client applications.

%see_base

%description -n libmysqlclient-devel -l ru_RU.UTF-8
Этот пакет содержит файлы заголовков и библиотеки интерфейса
прикладного уровня, необходимые для разработки клиентских
приложений, взаимодействующих с SQL-сервером MySQL.

%see_base_ru

%description -n libmysqlclient-devel-static
This package contains the development libraries for static linking
necessary to develop MySQL client applications.

%see_base

%description -n libmysqlclient-devel-static -l ru_RU.UTF-8
Этот пакет содержит статические библиотеки интерфейса прикладного уровня,
необходимые для разработки клиентских приложений,
взаимодействующих с SQL-сервером MySQL.

%see_base_ru

%prep
%setup -a98
%patch0 -p1
%patch1 -p1
%patch2 -p1
%patch5 -p1
%patch7 -p1
%patch9 -p1
%patch10 -p1
%patch11 -p1
%patch12 -p1

# boost 1.84.0 is now bundled in extra/boost, no patches needed

%patch201 -p1
%patch202 -p1
%patch203 -p1
%patch204 -p1
%patch205 -p1

# Disable LTO - causes linker issues with unittest library and is extremely slow
%define optflags_lto %nil

%ifarch %e2k
%patch2000 -p1
sed -i "/using __base/{N;N;s/^.*using __base.*EncodeBase.*friend __base.*$/EncodeBase_EDG/}" \
	router/src/mysql_protocol/include/mysqlrouter/classic_protocol_codec_*.h
sed -i "s/-Werror/-Wno-error/" mysql-shell/cmake/compiler.cmake
# error: cpio archive too big - 4381M
%define optflags_debug -g0
%endif

%ifarch %ix86
# 32-bit strict warnings in mysql-shell (sign-compare, narrowing) tripping -Werror
sed -i "s/-Werror/-Wno-error/" mysql-shell/cmake/compiler.cmake
%endif

%if_without mysql_router
sed -i 's/ADD_SUBDIRECTORY(router)/# ADD_SUBDIRECTORY(router)/' CMakeLists.txt
%endif

# make sure bundled library is not involved in building process
# TODO: unbundle as many as possible
rm -rf extra/icu

%build

%cmake \
	-DBUILD_CONFIG=mysql_release \
	-DFEATURE_SET="community" \
	-DINSTALL_LAYOUT=RPM \
	-DCMAKE_VERBOSE_MAKEFILE=ON \
	-DCMAKE_SKIP_INSTALL_RPATH:BOOL=OFF \
	-DCMAKE_C_FLAGS:STRING="$CFLAGS" \
	-DCMAKE_CXX_FLAGS:STRING="$CXXFLAGS" \
	-DCMAKE_INSTALL_PREFIX="%_prefix" \
	-DSYSCONFDIR="%_sysconfdir" \
	-DSYSCONF2DIR="%_sysconfdir/my.cnf.d" \
	-DINSTALL_INCLUDEDIR=include/mysql \
	-DINSTALL_INFODIR=share/info \
	-DINSTALL_LIBDIR="%_lib" \
	-DINSTALL_MANDIR=share/man \
	-DINSTALL_MYSQLSHAREDIR=share/mysql \
	-DINSTALL_MYSQLTESTDIR=share/mysql-test \
	-DINSTALL_PLUGINDIR="%_lib/mysql/plugin" \
	-DINSTALL_SBINDIR=sbin \
	-DINSTALL_SCRIPTDIR=sbin \
	-DINSTALL_SUPPORTFILESDIR=share/mysql \
	-DINSTALL_MYSQLDATADIR="%ROOT" \
	-DINSTALL_MYSQLKEYRINGDIR="/var/lib/mysql-keyring" \
	-DCMAKE_C_FLAGS_RELWITHDEBINFO="-DNDEBUG" \
	-DCMAKE_CXX_FLAGS_RELWITHDEBINFO="-DNDEBUG" \
	-DCMAKE_BUILD_TYPE=RelWithDebInfo \
	-DMYSQL_UNIX_ADDR="%ROOT/mysql.sock" \
	-DMYSQL_DATADIR="%ROOT" \
	-DMYSQL_USER=mysql \
	-DWITH_SSL=system \
	-DWITH_ZLIB=system \
	-DWITH_LZ4=system \
	-DWITH_LIBEVENT=system \
	-DWITH_EDITLINE=system \
	-DWITH_PROTOBUF=system \
	-DWITH_ICU=system \
	-DWITH_PIC=ON \
	-DWITH_EXTRA_CHARSETS=all \
	-DWITH_ARCHIVE_STORAGE_ENGINE=ON \
	-DWITH_BLACKHOLE_STORAGE_ENGINE=ON \
	-DWITH_INNOBASE_STORAGE_ENGINE=ON \
	-DWITH_PARTITION_STORAGE_ENGINE=ON \
	-DWITH_FEDERATED_STORAGE_ENGINE=ON \
	-DWITHOUT_EXAMPLE_STORAGE_ENGINE=ON \
	-DENABLED_LOCAL_INFILE=ON \
	-DWITH_READLINE=OFF \
	-DWITH_SYSTEMD=ON \
	-DCMAKE_C_FLAGS="%optflags" \
	-DCMAKE_CXX_FLAGS="%optflags" \
	-DWITH_BOOST=extra/boost/boost_1_84_0 \
%if_without mysql_router
	-DWITH_MYSQLX=OFF \
	-DWITH_ROUTER=OFF \
%endif
	-DCOMPILATION_COMMENT="(%distribution)" \
%if_with debug
	-DWITH_DEBUG=1 \
%endif
	-DMYSQL_SERVER_SUFFIX="-%release"

%cmake_build

%if_with mysql_shell
pushd mysql-shell
sed -i 's|#!/usr/bin/env python|#!/usr/bin/python3|' \
	python/packages/mysql_gadgets/__main__.py

%cmake \
	-DCMAKE_INSTALL_PREFIX=/usr \
	-DPython_ADDITIONAL_VERSIONS=%_python3_version \
	-DCMAKE_BUILD_TYPE=RelWithDebInfo \
	-DMYSQL_SOURCE_DIR=".." \
	-DMYSQL_BUILD_DIR="../%_cmake__builddir" \
	-DLINUX=TRUE \
	-DHAVE_PYTHON=1 \
	-DHAVE_V8=OFF \
	-DWITH_SSL=system \
	-DWITH_LZ4=system \
	-DWITH_ZLIB=system \
	-DWITH_ZSTD=system \
	-DWITH_PROTOBUF=system

%cmake_build
popd
%endif

%install
mkdir -p %buildroot{%_bindir,%_sbindir,%_includedir,%_mandir,%_datadir,/var/log/mysql}
mkdir -p %buildroot%ROOT/{etc,/%_lib,%_libdir,%_libdir/mysql/plugin/,dev,log,tmp,/var/{nis,yp/binding},db/mysql,usr/share/mysql/charsets}
touch %buildroot%ROOT{%_sysconfdir/{hosts,services,{host,nsswitch,resolv}.conf},/dev/urandom,/var/nis/NIS_COLD_START}
%if_with mysql_router
mkdir -p %buildroot%ROUTER_ROOT/{log,data/{,keyring},run}
%endif

%cmakeinstall_std

%if_with mysql_shell
pushd mysql-shell
%cmakeinstall_std
popd
%endif

%if_with server
# Install various helper scripts.
install -pD -m755 %SOURCE1 %buildroot%_initdir/mysqld
install -pD -m644 %SOURCE2 %buildroot%_sysconfdir/logrotate.d/mysql
install -pD -m755 %SOURCE3 %buildroot%_sbindir/safe_mysqld
install -pD -m755 %SOURCE4 %buildroot%_sbindir/mysqld_wrapper
install -pD -m750 %SOURCE6 %buildroot%_sysconfdir/chroot.d/mysql.lib
%if "%_libdir" == "/usr/lib64"
sed -i s,usr/lib,usr/lib64,g %buildroot%_sysconfdir/chroot.d/mysql.lib
%endif
install -pD -m750 %SOURCE7 %buildroot%_sysconfdir/chroot.d/mysql.conf
install -pD -m750 %SOURCE8 %buildroot%_sysconfdir/chroot.d/mysql.all
install -pD -m750 %SOURCE9 %buildroot%_sbindir/mysql_migrate
install -pD -m644 %SOURCE10 %buildroot%_sysconfdir/sysconfig/mysqld
install -pD -m755 %SOURCE16 %buildroot%_controldir/mysqld
install -pD -m755 %SOURCE17 %buildroot%_controldir/mysqld-chroot

# Backwards compatibility symlinks (ALT #14863)
ln -snf ../sbin/safe_mysqld %buildroot%_bindir/mysqld_safe
%endif

%if_with debug
ln -snf ../sbin/mysqld-debug %buildroot%_sbindir/mysqld
%endif

# Install configuration files.
install -pD -m644 %SOURCE25 %buildroot%_sysconfdir/my.cnf.d/client.cnf
install -pD -m644 %SOURCE27 %buildroot%_sysconfdir/my.cnf.d/mysql-clients.cnf
%if_with server
install -pD -m644 %SOURCE5 %buildroot%_sysconfdir/my.cnf
install -pD -m644 %SOURCE26 %buildroot%_sysconfdir/my.cnf.d/server.cnf
install -pD -m644 %SOURCE28 %buildroot%_sysconfdir/my.cnf.server/chroot.cnf
install -pD -m644 %SOURCE29 %buildroot%_sysconfdir/my.cnf.server/no-chroot.cnf

install -pD -m644 %SOURCE20 %buildroot%_tmpfilesdir/mysql.conf
install -pD -m644 %SOURCE21 %buildroot%_unitdir/mysqld.service
install -pD -m644 %SOURCE22 %buildroot%_sysconfdir/systemd/system/mysqld.service.d/user.conf
%endif
%if_with mysql_router
install -pD -m644 %SOURCE30 %buildroot%_sysconfdir/mysqlrouter/mysqlrouter.conf
%endif

# Fix libmysqlclient_r symlinks
(
	cd %buildroot%_libdir
	N="libmysqlclient_r.so"
	for l in $N.*; do
		if [ -h $l ]; then
			t=${l#$N}
			ln -sf libmysqlclient.so$t $N$t
		fi
	done
)

%if_with server
# Populate chroot with data to some extent.
install -pD -m644 %buildroot%_datadir/mysql/charsets/* \
		     %buildroot%ROOT%_datadir/mysql/charsets

(
	cd %buildroot%_datadir/mysql
	for i in */errmsg.sys; do
		install -pD -m644 $i  %buildroot%ROOT%_datadir/mysql/$i
	done
)
%endif


%if_with server
mkdir -p %buildroot%_docdir/MySQL-%version
install -p -m644 README %SOURCE14 %buildroot%_docdir/MySQL-%version
%endif

rm -f %buildroot%_bindir/safe_mysqld
rm -f %buildroot%_datadir/mysql/mysql{-*.spec,-log-rotate,.server}

%if_with server
touch %buildroot%ROOT/log/queries
touch %buildroot%_logdir/mysql/info
%endif

%if_with server
install -p -m 0750 -d %buildroot%_localstatedir/mysql-files
install -p -m 0700 -d %buildroot%_localstatedir/mysql-keyring
%endif

# not needed in rpm package
rm -rf %buildroot%_datadir/mysql-test
rm -f %buildroot%_libdir/mysql/plugin/*.la
rm -rf %buildroot%_libdir/mysql/plugin/debug
rm -f %buildroot%_bindir/mysql_embedded
rm -f %buildroot%_libdir/mysql/*.a
rm -f %buildroot%_datadir/mysql/magic
rm -f %buildroot%_datadir/mysql/mysqld_multi.server
rm -f %buildroot%_bindir/mysqld_pre_systemd
rm -f %buildroot%_libdir/libmysqlservices.a
rm -f %buildroot%_unitdir/mysqld@.service
rm -f %buildroot%_bindir/comp_err
%if_disabled static
rm -f %buildroot%_libdir/libmysqlclient*.a
%endif
%if_without mysql_router
rm -f %buildroot%_tmpfilesdir/mysqlrouter.conf
rm -f %buildroot%_unitdir/mysqlrouter.service
rm -f %buildroot%_sysconfdir/logrotate.d/mysqlrouter
rm -f %buildroot%_man1dir/mysqlrouter*
%endif

# broken manpages referencing missing paths
rm -f %buildroot%_man1dir/mysql{_client_,}test_embedded.1
rm -fr %buildroot/usr/share/info

%define get_datadir \
DATADIR=`/usr/bin/my_print_defaults mysqld |sed -ne 's/^--datadir=\\(.*\\)/\\1/pg' |tail -1` \
[ -n "$DATADIR" ] || { echo "Failed to read configuration"; exit 1; }

%if_with mysql_router 
%pre router
/usr/sbin/groupadd -r -f %mysqlrouter_user
/usr/sbin/useradd -r -g %mysqlrouter_user -d %ROUTER_ROOT -s /dev/null -c "MySQL router" -n %mysqlrouter_user >/dev/null 2>&1 ||:
if [ -e /etc/mysqlrouter/mysqlrouter.conf -a ! -e /etc/mysqlrouter/mysqlrouter.conf.rename ]; then
        mv -v /etc/mysqlrouter/mysqlrouter.conf /etc/mysqlrouter/mysqlrouter.conf.rename &&
        chown 0:0 /etc/mysqlrouter/mysqlrouter.conf.rename &&
        chmod 600 /etc/mysqlrouter/mysqlrouter.conf.rename ||
        { echo "Error moving mysqlrouter.conf" >&2; exit 1; }
fi

%post router
if [ -f /etc/mysqlrouter/mysqlrouter.conf.rename -a ! -L /etc/mysqlrouter/mysqlrouter.conf.rename -a ! -e /etc/mysqlrouter/mysqlrouter.conf ]; then
        mv -fv /etc/mysqlrouter/mysqlrouter.conf /etc/mysqlrouter/mysqlrouter.conf.rpmnew &&
        mv -v /etc/mysqlrouter/mysqlrouter.conf.rename /etc/mysqlrouter/mysqlrouter.conf &&
        chown 0:0 /etc/mysqlrouter/mysqlrouter.conf &&
        chmod 600 /etc/mysqlrouter/mysqlrouter.conf ||
        { echo "Error moving mysqlrouter/mysqlrouter.conf" >&2; mv -v /etc/mysqlrouter/mysqlrouter.conf.rename /etc/mysqlrouter/mysqlrouter.conf; }
fi
%endif

%postun server
if [ $1 = 0 ]; then
	rm -f %ROOT/lib/* %ROOT/var/yp/binding/*
fi

%preun server
%preun_service mysqld

%pre server
/usr/sbin/groupadd -r -f %mysqld_user
/usr/sbin/useradd -r -g %mysqld_user -d %ROOT -s /dev/null -c "MySQL server" -n %mysqld_user >/dev/null 2>&1 ||:

if [ ! -e %ROOT/my.cnf -a -f /etc/my.cnf -a ! -L /etc/my.cnf -a ! -e /etc/my.cnf.rename ]; then
	mv -v /etc/my.cnf /etc/my.cnf.rename &&
	chown 0:0 /etc/my.cnf.rename &&
	chmod 600 /etc/my.cnf.rename ||
	{ echo "Error moving my.cnf" >&2; exit 1; }
fi

%pre_control mysqld
%pre_control mysqld-chroot

echo "########################################################################"
echo "#              Attention! MySQL upgrade to %version                      #"
echo "########################################################################"
echo "#  Please beware: database format upgrade function has been moved      #"
echo "# from mysql_upgrade utility to mysqld server daemon since 8.0.16      #"
echo "#  DB upgrade attempt will be performed automatically after server     #"
echo "# package update. This can take the time, so wait patiently, please... #"
echo "#  If failure occures please refer to following manuals to recover:    #"
echo "# https://mysqlserverteam.com/mysql-8-0-16-mysql_upgrade-is-going-away #"
echo "# https://dev.mysql.com/doc/refman/8.0/en/upgrading.html               #"
echo "# https://dev.mysql.com/doc/refman/8.0/en/rebuilding-tables.html       #"
echo "########################################################################"

%post server
if [ -f /etc/my.cnf.rename -a ! -L /etc/my.cnf.rename -a ! -e /etc/my.cnf ]; then
	mv -fv %ROOT/my.cnf %ROOT/my.cnf.rpmnew &&
	mv -v /etc/my.cnf.rename %ROOT/my.cnf &&
	chown 0:0 %ROOT/my.cnf &&
	chmod 600 %ROOT/my.cnf ||
	{ echo "Error moving my.cnf" >&2; mv -v /etc/my.cnf.rename /etc/my.cnf; }
fi

if grep "^[[:space:]]*skip-bdb[[:space:]]*$" /var/lib/mysql/my.cnf > /dev/null 2>&1; then
	sed -i "s/^[[:space:]]*skip-bdb[[:space:]]*$/#skip-bdb/" /var/lib/mysql/my.cnf;
fi

if grep "^[[:space:]]*bdb-logdir=" /var/lib/mysql/my.cnf > /dev/null 2>&1; then
	sed -i "s/^[[:space:]]*bdb-logdir=/#bdb-logdir=/" /var/lib/mysql/my.cnf;
fi


if grep "^[[:space:]]*skip-locking[[:space:]]*$" /var/lib/mysql/my.cnf > /dev/null 2>&1; then
	sed -i "s/^[[:space:]]*skip-locking[[:space:]]*$/skip-external-locking/" /var/lib/mysql/my.cnf;
fi

# Upgrade deprecated utf8 (alias for utf8mb3) charset/collation to utf8mb4
# in existing config to prevent server startup failure after package upgrade
SERVER_CNF=%_sysconfdir/my.cnf.d/server.cnf
if [ -f "$SERVER_CNF" ]; then
	sed -i \
		-e 's/^\([[:space:]]*collation-server[[:space:]]*=[[:space:]]*\)utf8_/\1utf8mb4_/' \
		-e 's/^\([[:space:]]*character-set-server[[:space:]]*=[[:space:]]*\)utf8[[:space:]]*$/\1utf8mb4/' \
		-e "s/^\([[:space:]]*init-connect[[:space:]]*=[[:space:]]*'SET NAMES \)utf8'/\1utf8mb4 COLLATE utf8mb4_general_ci'/" \
		"$SERVER_CNF"
fi

rm -rf %ROOT/dev
%_sysconfdir/chroot.d/mysql.all force

%post_control -s local mysqld
%post_control -s enabled mysqld-chroot


# see also http://dev.mysql.com/doc/refman/5.5/en/upgrading.html
%get_datadir
if [ "$DATADIR" = / ]; then
	# Have to update configuration manually.
	sed -i 's,^datadir=/$,datadir=/db,g' /etc/my.cnf &&
		DATADIR=`/usr/bin/my_print_defaults mysqld |sed -ne 's/^--datadir=\(.*\)/\1/pg' |tail -1` ||
		{ echo "Failed to update configuration"; exit 1; }
fi

NEED_RESTART=
if [ -f "%ROOT/mysql/db.frm" -a ! -f "%ROOT$DATADIR/mysql/db.frm" ]; then
	%_initdir/mysqld status &>/dev/null && %_initdir/mysqld stop && NEED_RESTART=1 ||:
	(cd %ROOT
	install -d -m750 -o %mysqld_user -g adm ".$DATADIR"
	for d in `find -mindepth 1 -maxdepth 1 -type d |grep -Ev '\./(dev|etc|lib|log|tmp|db)$'`; do
		mv -i "$d" ".$DATADIR/$d"
	done)
	echo "Database root have been moved to $DATADIR"
fi

# refer to https://bugs.mysql.com/bug.php?id=95165
if [ -f "%ROOT$DATADIR/mysql_upgrade_info" ]; then
        echo "MySQL-server: %ROOT$DATADIR/mysql_upgrade_info present - changing owner to %mysqld_user:%mysqld_user"
        chown %mysqld_user:%mysqld_user %ROOT$DATADIR/mysql_upgrade_info
fi

if [ -n "$NEED_RESTART" ]; then
	%_initdir/mysqld start ||:
else
	%post_service mysqld
fi

%triggerin server -- MySQL-server < 5.7.21-alt1
#if pre 5.7.21 installation of server have never been run, we should
#remove empty /var/lib/mysql/db/mysql dir to enable --initialize sequence
%get_datadir
# look for empty dir 
if [ "$(ls -A %ROOT$DATADIR/mysql)" ]; then
#     echo "Database dir is not Empty"
     echo "%ROOT$DATADIR/mysql"
else
#    echo "Database dir is Empty, removing"
    rmdir %ROOT$DATADIR/mysql ||:
fi

echo "####################################################################"
echo "#              Attention! MySQL upgrade 5.5.xx -> %version           #"
echo "####################################################################"
echo "#  Please backup your data before you start conversion!            #"
echo "#  You may need database format conversion for correct operation:  #"
echo "# 1. run server: /usr/sbin/mysqld -C utf8 --skip-grant-tables &    #"
echo "# 2. run converter:  /usr/bin/mysql_upgrade                        #"
echo "#  To ensure the conversion succeeded:                             #"
echo "# 3. cat %ROOT$DATADIR/mysql_upgrade_info                      #"
echo "# MySQL version should be displayed as: \"%version\"                   #"
echo "####################################################################"

%triggerpostun server -- MySQL-server < 5.5.28-alt1
%get_datadir
# they've moved innodb to plugins in later 5.1 just to move it back in 5.5, sigh
if [ -f /var/lib/mysql/my.cnf -a -f "%ROOT$DATADIR/ibdata1" ]; then
	if grep "^plugin-load=innodb=ha_innodb_plugin\.so" /var/lib/mysql/my.cnf; then
		echo "  WARNING: if InnoDB is used, please examine /var/lib/mysql/my.cnf*"
		echo "  and ensure that the *builtin* innodb is in use again"
	fi
fi

%check
# Exclude NDB tests - they require /proc and /sys which are not available in chroot
# On i586 exclude merge_innodb_tests-t: statistical hash distribution checks
# (ut0rnd.hash_uint64_pair_distribution) fail on 32-bit where size_t/ulong
# types differ; MySQL 8.x server is not tested by upstream on 32-bit anyway.
%ifarch %ix86
cd %_cmake__builddir && ctest --output-on-failure -R '.*-t' -E '^merge_innodb_tests-t$' -LE NDB -j4
%else
cd %_cmake__builddir && ctest --output-on-failure -R '.*-t' -LE NDB -j4
%endif

%if_with libs
%files -n libmysqlclient%soname
%_libdir/libmysqlclient*.so.*
%endif

%if_with devel
%files -n libmysqlclient-devel
%_bindir/mysql_config
%_libdir/libmysqlclient*.so
%_includedir/*
%_man1dir/mysql_config.1*
%_aclocaldir/mysql.m4
%_pkgconfigdir/*.pc
%endif

%if_enabled static
%files -n libmysqlclient-devel-static
%_libdir/libmysqlclient*.a
%_libdir/mysql
%_pkgconfigdir/*.pc
%endif

%files client
%dir %_sysconfdir/my.cnf.d
%config(noreplace) %_sysconfdir/my.cnf.d/client.cnf
%config(noreplace) %_sysconfdir/my.cnf.d/mysql-clients.cnf
%_bindir/innochecksum
%_bindir/my_print_defaults
%_bindir/mysql
%_bindir/mysql_client_test
%_bindir/mysqladmin
%_bindir/mysqlbinlog
%_bindir/mysqlcheck
%_bindir/mysqldump
%_bindir/mysqlimport
%_bindir/mysqlshow
%_bindir/mysqltest
%_bindir/mysqltest_safe_process
%{?_with_mysql_router:%_bindir/mysqlxtest}
%_bindir/mysqlslap
%_bindir/mysql_config_editor
%_bindir/ibd2sdi
%_bindir/perror
%_mandir/man?/*
%exclude %_man1dir/mysql_config.1*
%{?_with_mysql_router:%exclude %_man1dir/mysqlrouter*}
%{?_with_mysql_shell:%exclude %_man1dir/mysqlsh.1*}
%exclude %_man8dir/mysqld.8*

%if_with mysql_router
%files router
%config(noreplace) %_sysconfdir/mysqlrouter/mysqlrouter.conf
%config(noreplace) %_sysconfdir/logrotate.d/mysqlrouter
%_tmpfilesdir/mysqlrouter.conf
%_unitdir/mysqlrouter.service
%dir %_libdir/mysqlrouter
%_libdir/mysqlrouter/*
%_bindir/mysqlrouter
%_bindir/mysqlrouter_passwd
%_bindir/mysqlrouter_keyring
%_bindir/mysqlrouter_plugin_info
%attr(3771,root,mysqlrouter) %dir %ROUTER_ROOT
%attr(3770,root,mysqlrouter) %dir %ROUTER_ROOT/data
%attr(750,mysqlrouter,mysqlrouter) %ROUTER_ROOT/data/keyring
%attr(3770,root,mysqlrouter) %dir %ROUTER_ROOT/run
%attr(3770,root,mysqlrouter) %dir %ROUTER_ROOT/log
%_man1dir/mysqlrouter*
%endif

%if_with mysql_shell
%files shell
%doc mysql-shell/README mysql-shell/LICENSE
%_bindir/mysqlsh
%_bindir/mysql-secret-store-login-path
%_datadir/mysqlsh
%_man1dir/mysqlsh.1*

%files -n python3-module-mysqlsh
%_libexecdir/mysqlsh
%endif

%if_with server
%files server-perl
%_bindir/mysqldumpslow
%endif

%files server
%_initdir/*
%config(noreplace) %_sysconfdir/sysconfig/*
%config(noreplace) %_sysconfdir/logrotate.d/mysql
%config(noreplace) %_sysconfdir/control.d/facilities/*
%config %_sysconfdir/chroot.d/*
%config(noreplace) %_sysconfdir/my.cnf
%config(noreplace) %_sysconfdir/my.cnf.d/server.cnf
%_sysconfdir/my.cnf.server
%config(noreplace) %_sysconfdir/my.cnf.server/*.cnf
%_tmpfilesdir/mysql.conf
%_unitdir/mysqld.service
%config(noreplace) %_sysconfdir/systemd/system/mysqld.service.d/user.conf

%_bindir/*isam*
%_bindir/mysql_secure_installation
%_bindir/mysql_tzinfo_to_sql
%_bindir/mysqld_safe
%_bindir/mysql_keyring_encryption_test
%_bindir/mysql_migrate_keyring
%_bindir/mysql_test_event_tracking
%_sbindir/*
%_libdir/mysql/plugin
%_datadir/mysql
%attr(750,root,adm) %dir /var/log/mysql
%ghost %verify(not md5 mtime size) /var/log/mysql/*
%attr(0770,root,mysql) %dir %_localstatedir/mysql-files
%attr(0700,mysql,mysql) %dir %_localstatedir/mysql-keyring
%dir %_docdir/MySQL-%version
%_docdir/MySQL-%version/README*
%_man8dir/mysqld.8*
%attr(3771,root,mysql) %dir %ROOT
%attr(710,root,mysql) %dir %ROOT/%_lib
%attr(710,root,mysql) %dir %ROOT/%_libdir
%attr(710,root,mysql) %dir %ROOT/%_libdir/mysql
%attr(710,root,mysql) %dir %ROOT/%_libdir/mysql/plugin
%attr(710,root,mysql) %dir %ROOT%_sysconfdir
%ghost %ROOT%_sysconfdir/hosts
%ghost %ROOT%_sysconfdir/services
%ghost %ROOT%_sysconfdir/*.conf
%dir %ROOT/dev
%ghost %ROOT/dev/urandom
%attr(710,root,mysql) %dir %ROOT/var
%dir %ROOT/var/nis
%ghost %ROOT/var/nis/NIS_COLD_START
%dir %ROOT/var/yp
%dir %ROOT/var/yp/binding
%dir %ROOT/usr
%dir %ROOT%_datadir
%ROOT%_datadir/mysql
%attr(3770,root,mysql) %dir %ROOT/db
%attr(750,mysql,mysql) %ghost %ROOT/db/*
%attr(3770,root,mysql) %dir %ROOT/log
%attr(660,mysql,mysql) %ghost %verify(not md5 mtime size) %ROOT/log/*
%attr(3770,root,mysql) %dir %ROOT/tmp

%changelog
* Wed Dec 02 2026 Nikolai Kostrigin <nickel@altlinux.org> 8.4.13.1-alt1
- new version 8.4.13 -> 8.4.13.1

* Thu Nov 12 2026 Ajrat Makhmutov <rauty@altlinux.org> 8.4.13-alt2
- Fix FTBFS with protobuf 36 nodiscard annotations.
- Fix MySQL Shell FTBFS with GCC 16 array-bounds diagnostics.

* Wed Oct 21 2026 Nikolai Kostrigin <nickel@altlinux.org> 8.4.13-alt1
- new version 8.4.11 -> 8.4.13
  + (fixes: CVE-2026-101607, CVE-2026-101608, CVE-2026-101609, CVE-2026-101610)
  + (fixes: CVE-2026-101611, CVE-2026-101612, CVE-2026-101613, CVE-2026-101614)
  + (fixes: CVE-2026-101615, CVE-2026-101616, CVE-2026-101617, CVE-2026-101618)
  + (fixes: CVE-2026-101619, CVE-2026-101621, CVE-2026-101622, CVE-2026-101623)
  + (fixes: CVE-2026-101624, CVE-2026-101627, CVE-2026-101679, CVE-2026-101721)
  + (fixes: CVE-2026-101724, CVE-2026-101725, CVE-2026-101726, CVE-2026-101727)
  + (fixes: CVE-2026-101728, CVE-2026-101729, CVE-2026-101730, CVE-2026-101731)
  + (fixes: CVE-2026-101732, CVE-2026-101733, CVE-2026-101747, CVE-2026-101748)
  + (fixes: CVE-2026-101750, CVE-2026-101751, CVE-2026-101754, CVE-2026-101760)
  + (fixes: CVE-2026-101761, CVE-2026-101762, CVE-2026-101766, CVE-2026-101770)
  + (fixes: CVE-2026-101771, CVE-2026-101772, CVE-2026-101773, CVE-2026-101774)
  + (fixes: CVE-2026-101775, CVE-2026-101776, CVE-2026-101778, CVE-2026-101779)
  + (fixes: CVE-2026-101780, CVE-2026-101781, CVE-2026-101784, CVE-2026-101785)
  + (fixes: CVE-2026-101787, CVE-2026-101788, CVE-2026-101789, CVE-2026-101794)
  + (fixes: CVE-2026-101795, CVE-2026-101796, CVE-2026-101797, CVE-2026-101798)
  + (fixes: CVE-2026-101799, CVE-2026-101800, CVE-2026-101801, CVE-2026-101802)
  + (fixes: CVE-2026-101803)

* Thu Aug 13 2026 Nikolai Kostrigin <nickel@altlinux.org> 8.4.11-alt1
- 8.4.10 -> 8.4.11
  + (fixes: CVE-2026-46936, CVE-2026-47012, CVE-2026-47023, CVE-2026-47052)
  + (fixes: CVE-2026-47064, CVE-2026-60145, CVE-2026-60163, CVE-2026-60177)
  + (fixes: CVE-2026-60178, CVE-2026-60182, CVE-2026-60183, CVE-2026-60184)
  + (fixes: CVE-2026-60185, CVE-2026-60186, CVE-2026-60187, CVE-2026-60188)
  + (fixes: CVE-2026-60189, CVE-2026-60190, CVE-2026-60191, CVE-2026-60314)
  + (fixes: CVE-2026-60315, CVE-2026-60316, CVE-2026-60331, CVE-2026-60332)
  + (fixes: CVE-2026-60585, CVE-2026-60725, CVE-2026-60747, CVE-2026-61081)
  + (fixes: CVE-2026-61094, CVE-2026-61096, CVE-2026-61109)
- update alt-allow-32bit patch 8.4.9 -> 8.4.11
  + drop dict0dict.cc hunk (rec_max_size is now size_t upstream)

* Mon Jun 29 2026 Nikolai Kostrigin <nickel@altlinux.org> 8.4.10-alt1
- new version 8.4.9 -> 8.4.10
- update mysql-shell 8.4.9 -> 8.4.10
- add mysql-shell alt-fix-python-include-order patch

* Wed Jun 03 2026 Nikolai Kostrigin <nickel@altlinux.org> 8.4.9-alt1
- update mysql-server 8.4.8 -> 8.4.9
  + (fixes: CVE-2026-21998, CVE-2026-22001, CVE-2026-22002, CVE-2026-22004)
  + (fixes: CVE-2026-22005, CVE-2026-22009, CVE-2026-22015, CVE-2026-22017)
  + (fixes: CVE-2026-34270, CVE-2026-34271, CVE-2026-34276, CVE-2026-34303)
  + (fixes: CVE-2026-34304, CVE-2026-34308, CVE-2026-35236, CVE-2026-35237)
  + (fixes: CVE-2026-35238, CVE-2026-35239, CVE-2026-35240)
- update alt-allow-32bit patch 8.4.8 -> 8.4.9
- update mysql-shell 8.4.8 -> 8.4.9
  + (fixes: CVE-2026-34317, CVE-2026-34318, CVE-2026-34319)

* Wed May 28 2026 Nikolai Kostrigin <nickel@altlinux.org> 8.4.8-alt2
- fix auto-upgrade deprecated utf8 charset to utf8mb4 on package update
- add Obsoletes for previous soname devel packages
- build on all architectures including i586 with identical multi-arch packages
- move mysqlsh man page from client to shell subpackage
- add mysql-shell-8.4.8-alt-fix-string-view-concatenation patch
- introduce Epoch for libmysqlclient to override interference with mariadb in p8
- move libmysqlclient subpackages after non-Epoch ones to prevent Epoch leaking
- quit providing versioned libmysqlclient*-devel subpackages
- fix license tags: specify accurate per-subpackage licenses for bundled components
- transition to LTS version (closes: #52943)
- vulnerabilities fixed:
  + (fixes: CVE-2026-21936, CVE-2026-21937, CVE-2026-21941)
  + (fixes: CVE-2026-21948, CVE-2026-21964, CVE-2026-21968)

* Wed Jan 22 2026 Anton Farygin <rider@altlinux.org> 8.4.8-alt1
- update to MySQL 8.4.8 LTS
- update mysql-shell to 8.4.8
- boost 1.84.0 is now bundled in extra/boost (removed separate archive)
- library soname changed from 21 to 24
- updated all patches for new version
- removed obsolete boost patches (not needed for boost 1.84.0)
- updated client completion patch for 8.4
- removed mysqlpump and zlib_decompress (deprecated/removed in 8.4)
- disable LTO (causes linker issues with unittest library)
- enable mysql_router and X Plugin for InnoDB Cluster support
- add unit tests in %%check (excluding NDB tests)
- build only client library on i586 (MySQL 8.x server is 64-bit only)

* Mon Nov 24 2025 Nikolai Kostrigin <nickel@altlinux.org> 8.0.44-alt1
- new version
  + (fixes: CVE-2025-53040, CVE-2025-53042, CVE-2025-53044, CVE-2025-53045)
  + (fixes: CVE-2025-53053, CVE-2025-53054, CVE-2025-53062, CVE-2025-53069)
- update mysql-shell 8.0.43 -> 8.0.44

* Thu Sep 11 2025 Nikolai Kostrigin <nickel@altlinux.org> 8.0.43-alt2
- fix default charset name for init-connect variable (closes: #55936)

* Tue Sep 02 2025 Nikolai Kostrigin <nickel@altlinux.org> 8.0.43-alt1
- new version
  + (fixes: CVE-2025-50076, CVE-2025-50077, CVE-2025-50078, CVE-2025-50079)
  + (fixes: CVE-2025-50080, CVE-2025-50081, CVE-2025-50082, CVE-2025-50083)
  + (fixes: CVE-2025-50084, CVE-2025-50085, CVE-2025-50086, CVE-2025-50087)
  + (fixes: CVE-2025-50088, CVE-2025-50091, CVE-2025-50092, CVE-2025-50093)
  + (fixes: CVE-2025-50094, CVE-2025-50096, CVE-2025-50097, CVE-2025-50098)
  + (fixes: CVE-2025-50099, CVE-2025-50100, CVE-2025-50101, CVE-2025-50102)
  + (fixes: CVE-2025-50104, CVE-2025-53023)
- update mysql-shell 8.0.42 -> 8.0.43

* Fri May 30 2025 Nikolai Kostrigin <nickel@altlinux.org> 8.0.42-alt2
- quit forcing obsolete defaults for charset and symbolic links (closes: #53370)
  + server.cnf: add a hint for activating sql strict mode

* Mon May 19 2025 Nikolai Kostrigin <nickel@altlinux.org> 8.0.42-alt1
- new version
  + (fixes: CVE-2025-21574, CVE-2025-21575, CVE-2025-21577, CVE-2025-21579)
  + (fixes: CVE-2025-21580, CVE-2025-21581, CVE-2025-21584, CVE-2025-21585)
  + (fixes: CVE-2025-30681, CVE-2025-30682, CVE-2025-30683, CVE-2025-30684)
  + (fixes: CVE-2025-30685, CVE-2025-30687, CVE-2025-30688, CVE-2025-30689)
  + (fixes: CVE-2025-30693, CVE-2025-30695, CVE-2025-30696, CVE-2025-30699)
  + (fixes: CVE-2025-30703, CVE-2025-30704, CVE-2025-30705, CVE-2025-30715)
  + (fixes: CVE-2025-30721)
- update mysql-shell 8.0.41 -> 8.0.42
- repo cleanup: remove multiple obsolete patches

* Wed Feb 05 2025 Nikolai Kostrigin <nickel@altlinux.org> 8.0.41-alt1
- new version
  + (fixes: CVE-2025-21490, CVE-2025-21491, CVE-2025-21492, CVE-2025-21494)
  + (fixes: CVE-2025-21497, CVE-2025-21500, CVE-2025-21501, CVE-2025-21503)
  + (fixes: CVE-2025-21504, CVE-2025-21505, CVE-2025-21518, CVE-2025-21519)
  + (fixes: CVE-2025-21520, CVE-2025-21521, CVE-2025-21522, CVE-2025-21523)
  + (fixes: CVE-2025-21525, CVE-2025-21529, CVE-2025-21531, CVE-2025-21534)
  + (fixes: CVE-2025-21536, CVE-2025-21540, CVE-2025-21543, CVE-2025-21546)
  + (fixes: CVE-2025-21555, CVE-2025-21559)
- update mysql-shell 8.0.40 -> 8.0.41

* Fri Oct 18 2024 Nikolai Kostrigin <nickel@altlinux.org> 8.0.40-alt1
- new version
  + (fixes: CVE-2024-21193, CVE-2024-21194, CVE-2024-21196, CVE-2024-21197)
  + (fixes: CVE-2024-21198, CVE-2024-21199, CVE-2024-21200, CVE-2024-21201)
  + (fixes: CVE-2024-21203, CVE-2024-21207, CVE-2024-21212, CVE-2024-21213)
  + (fixes: CVE-2024-21218, CVE-2024-21219, CVE-2024-21230, CVE-2024-21231)
  + (fixes: CVE-2024-21236, CVE-2024-21237, CVE-2024-21238, CVE-2024-21239)
  + (fixes: CVE-2024-21241, CVE-2024-21247)
- update mysql-shell 8.0.38 -> 8.0.40

* Tue Oct 15 2024 Andrey Cherepanov <cas@altlinux.org> 8.0.39-alt1.1
- disable use Faster TLS model (ALT #45499).

* Tue Aug 27 2024 Nikolai Kostrigin <nickel@altlinux.org> 8.0.39-alt1
- new version
  + (fixes: CVE-2024-20996, CVE-2024-21125, CVE-2024-21127, CVE-2024-21129)
  + (fixes: CVE-2024-21130, CVE-2024-21134, CVE-2024-21135, CVE-2024-21137)
  + (fixes: CVE-2024-21142, CVE-2024-21157, CVE-2024-21159, CVE-2024-21160)
  + (fixes: CVE-2024-21162, CVE-2024-21163, CVE-2024-21165, CVE-2024-21166)
  + (fixes: CVE-2024-21171, CVE-2024-21173, CVE-2024-21177, CVE-2024-21179)
  + (fixes: CVE-2024-21185)
- update mysql-shell 8.0.37 -> 8.0.38

* Wed May 22 2024 Ilya Kurdyukov <ilyakurdyukov@altlinux.org> 8.0.37-alt1.1
- update alt-e2k patch: 8.0.35 -> 8.0.37

* Sun May 19 2024 Nikolai Kostrigin <nickel@altlinux.org> 8.0.37-alt1
- new version
  + (fixes: CVE-2024-20993, CVE-2024-20994, CVE-2024-20998, CVE-2024-21000)
  + (fixes: CVE-2024-21008, CVE-2024-21009, CVE-2024-21013, CVE-2024-21015)
  + (fixes: CVE-2024-21047, CVE-2024-21049, CVE-2024-21050, CVE-2024-21051)
  + (fixes: CVE-2024-21052, CVE-2024-21053, CVE-2024-21054, CVE-2024-21055)
  + (fixes: CVE-2024-21056, CVE-2024-21057, CVE-2024-21060, CVE-2024-21061)
  + (fixes: CVE-2024-21062, CVE-2024-21069, CVE-2024-21087, CVE-2024-21096)
  + (fixes: CVE-2024-21102)
- update mysql-shell 8.0.36 -> 8.0.37

* Thu Jan 18 2024 Nikolai Kostrigin <nickel@altlinux.org> 8.0.36-alt1
- new version
  + (fixes: CVE-2024-20960, CVE-2024-20961, CVE-2024-20962, CVE-2024-20963)
  + (fixes: CVE-2024-20964, CVE-2024-20965, CVE-2024-20966, CVE-2024-20967)
  + (fixes: CVE-2024-20968, CVE-2024-20969, CVE-2024-20970, CVE-2024-20971)
  + (fixes: CVE-2024-20972, CVE-2024-20973, CVE-2024-20974, CVE-2024-20975)
  + (fixes: CVE-2024-20976, CVE-2024-20977, CVE-2024-20978, CVE-2024-20981)
  + (fixes: CVE-2024-20982, CVE-2024-20983, CVE-2024-20984, CVE-2024-20985)
- update mysql-shell 8.0.35 -> 8.0.36

* Mon Nov 20 2023 Ilya Kurdyukov <ilyakurdyukov@altlinux.org> 8.0.35-alt1.1
- update alt-e2k patch: 8.0.30 -> 8.0.35

* Fri Nov 17 2023 Nikolai Kostrigin <nickel@altlinux.org> 8.0.35-alt1
- new version
  + (fixes: CVE-2023-2650, CVE-2023-22015, CVE-2023-22026, CVE-2023-22028)
  + (fixes: CVE-2023-22032, CVE-2023-22059, CVE-2023-22064, CVE-2023-22065)
  + (fixes: CVE-2023-22066, CVE-2023-22068, CVE-2023-22070, CVE-2023-22078)
  + (fixes: CVE-2023-22079, CVE-2023-22084, CVE-2023-22092, CVE-2023-22095)
  + (fixes: CVE-2023-22097, CVE-2023-22103, CVE-2023-22104, CVE-2023-22110)
  + (fixes: CVE-2023-22111, CVE-2023-22112, CVE-2023-22113, CVE-2023-22114)
  + (fixes: CVE-2023-22115, CVE-2023-38545)
  + (closes: #48120)
- update mysql-shell 8.0.34 -> 8.0.35

* Fri Nov 17 2023 Nikolai Kostrigin <nickel@altlinux.org> 8.0.34-alt1
- new version
  + (fixes: CVE-2022-4899, CVE-2023-21950, CVE-2023-22005, CVE-2023-22007)
  + (fixes: CVE-2023-22008, CVE-2023-22033, CVE-2023-22038, CVE-2023-22046)
  + (fixes: CVE-2023-22048, CVE-2023-22053, CVE-2023-22054, CVE-2023-22056)
  + (fixes: CVE-2023-22057, CVE-2023-22058)
- update mysql-shell 8.0.33 -> 8.0.34
- remove upstream-set-variables-to-parent-scope-in-cmake-functions patch
- remove alt-Restore-system-ZLIB-version-determination-in-CMake-f patch

* Fri Nov 17 2023 Nikolai Kostrigin <nickel@altlinux.org> 8.0.33-alt1
- new version
  + (fixes: CVE-2022-37434, CVE-2022-43551, CVE-2023-0215, CVE-2023-21911)
  + (fixes: CVE-2023-21912, CVE-2023-21913, CVE-2023-21917, CVE-2023-21919)
  + (fixes: CVE-2023-21920, CVE-2023-21929, CVE-2023-21933, CVE-2023-21935)
  + (fixes: CVE-2023-21940, CVE-2023-21945, CVE-2023-21946, CVE-2023-21947)
  + (fixes: CVE-2023-21953, CVE-2023-21955, CVE-2023-21962, CVE-2023-21963)
  + (fixes: CVE-2023-21966, CVE-2023-21972, CVE-2023-21976, CVE-2023-21977)
  + (fixes: CVE-2023-21980, CVE-2023-21982)
- update mysql-shell 8.0.32 -> 8.0.33
- update alt-chroot patch 8.0.31->8.0.33
- update alt-disable-run-libmysql_api_test patch 8.0.29->8.0.33
- fix system zlib autodetection in CMake files
  + add upstream-set-variables-to-parent-scope-in-cmake-functions patch
  + add alt-Restore-system-ZLIB-version-determination-in-CMake-f patch
- remove alt-upstream-gcc13 patch

* Fri Nov 17 2023 Nikolai Kostrigin <nickel@altlinux.org> 8.0.32-alt1
- new version
  + (fixes: CVE-2022-32221, CVE-2023-21868, CVE-2023-21875, CVE-2023-21869)
  + (fixes: CVE-2023-21877, CVE-2023-21880, CVE-2023-21872, CVE-2023-21871)
  + (fixes: CVE-2023-21836, CVE-2023-21887, CVE-2023-21863, CVE-2023-21864)
  + (fixes: CVE-2023-21865, CVE-2023-21866, CVE-2023-21867, CVE-2023-21870)
  + (fixes: CVE-2023-21873, CVE-2023-21876, CVE-2023-21878, CVE-2023-21879)
  + (fixes: CVE-2023-21881, CVE-2023-21883, CVE-2023-21840, CVE-2023-21882)
  + (fixes: CVE-2023-21874)
- update mysql-shell 8.0.31 -> 8.0.32
  + (fixes: CVE-2020-10735, CVE-2020-36242)
- update alt-upstream-gcc13 patch 8.0.31 -> 8.0.32

* Wed Nov 15 2023 Nikolai Kostrigin <nickel@altlinux.org> 8.0.31-alt1
- new version
  + (fixes: CVE-2022-2097, CVE-2022-21589, CVE-2022-21592, CVE-2022-21594)
  + (fixes: CVE-2022-21595, CVE-2022-21599, CVE-2022-21600, CVE-2022-21604)
  + (fixes: CVE-2022-21605, CVE-2022-21607, CVE-2022-21608, CVE-2022-21611)
  + (fixes: CVE-2022-21617, CVE-2022-21625, CVE-2022-21632, CVE-2022-21633)
  + (fixes: CVE-2022-21635, CVE-2022-21637, CVE-2022-21638, CVE-2022-21640)
  + (fixes: CVE-2022-21641, CVE-2022-39400, CVE-2022-39408, CVE-2022-39410)
- update mysql-shell 8.0.30 -> 8.0.31
  + (fixes: CVE-2022-39402, CVE-2022-39403)
- update alt-chroot patch 8.0.21 -> 8.0.31 (thanks aibure@ for fix)
- update alt-upstream-gcc13 patch 8.0.30 -> 8.0.31

* Fri Jul 14 2023 Gleb F-Malinovskiy <glebfm@altlinux.org> 8.0.30-alt2
- NMU: backported upstream commits to fix FTBFS with gcc13 (thx Tor Didriksen).

* Sat Sep 03 2022 Ilya Kurdyukov <ilyakurdyukov@altlinux.org> 8.0.30-alt1.1
- update alt-e2k patch: 8.0.28 -> 8.0.30

* Wed Aug 24 2022 Nikolai Kostrigin <nickel@altlinux.org> 8.0.30-alt1
- new version
  + (fixes: CVE-2018-25032, CVE-2022-1292, CVE-2022-21455, CVE-2022-21509)
  + (fixes: CVE-2022-21515, CVE-2022-21517, CVE-2022-21522, CVE-2022-21525)
  + (fixes: CVE-2022-21526, CVE-2022-21527, CVE-2022-21528, CVE-2022-21529)
  + (fixes: CVE-2022-21530, CVE-2022-21531, CVE-2022-21534, CVE-2022-21537)
  + (fixes: CVE-2022-21538, CVE-2022-21539, CVE-2022-21547, CVE-2022-21553)
  + (fixes: CVE-2022-21556, CVE-2022-21569, CVE-2022-27778)
- update mysql-shell 8.0.29 -> 8.0.30 (fixes: CVE-2022-21535)
- spec: fix license ambiguity

* Thu Jun 30 2022 Nikolai Kostrigin <nickel@altlinux.org> 8.0.29-alt1
- new version
  + (fixes: CVE-2021-22570, CVE-2022-0778, CVE-2022-21454, CVE-2022-21457)
  + (fixes: CVE-2022-21425, CVE-2022-21440, CVE-2022-21459, CVE-2022-21478)
  + (fixes: CVE-2022-21479, CVE-2022-21418, CVE-2022-21417, CVE-2022-21413)
  + (fixes: CVE-2022-21427, CVE-2022-21412, CVE-2022-21414, CVE-2022-21435)
  + (fixes: CVE-2022-21436, CVE-2022-21437, CVE-2022-21438, CVE-2022-21452)
  + (fixes: CVE-2022-21462, CVE-2022-21415, CVE-2022-21451, CVE-2022-21444)
  + (fixes: CVE-2022-21460, CVE-2022-21423)
- update mysql-shell 8.0.28 -> 8.0.29
- update alt-disable-run-libmysql_api_test patch
- update bundled boost headers 1.73.0 -> 1.77.0
- spec: turn build of mysql-shell and mysql-router off
- add boostfix_multiprecision_issue_419-ppc64le patch

* Tue Feb 15 2022 Michael Shigorin <mike@altlinux.org> 8.0.28-alt1.1
- update alt-e2k patch: 8.0.27 -> 8.0.28 (ilyakurdyukov@)

* Wed Jan 19 2022 Nikolai Kostrigin <nickel@altlinux.org> 8.0.28-alt1
- new version
  + (fixes: CVE-2021-22946, CVE-2022-21245, CVE-2022-21249, CVE-2022-21253)
  + (fixes: CVE-2022-21254, CVE-2022-21256, CVE-2022-21264, CVE-2022-21265)
  + (fixes: CVE-2022-21270, CVE-2022-21278, CVE-2022-21297, CVE-2022-21301)
  + (fixes: CVE-2022-21302, CVE-2022-21303, CVE-2022-21304, CVE-2022-21339)
  + (fixes: CVE-2022-21342, CVE-2022-21344, CVE-2022-21348, CVE-2022-21351)
  + (fixes: CVE-2022-21352, CVE-2022-21358, CVE-2022-21362, CVE-2022-21367)
  + (fixes: CVE-2022-21368, CVE-2022-21370, CVE-2022-21372, CVE-2022-21374)
  + (fixes: CVE-2022-21378, CVE-2022-21379)
- update mysql-shell 8.0.27 -> 8.0.28
- unbundle libicu
- add libssh-devel to BR: for mysql-router

* Sat Jan 15 2022 Ilya Kurdyukov <ilyakurdyukov@altlinux.org> 8.0.27-alt1.1
- update alt-e2k-fixes patch 8.0.26 -> 8.0.27

* Mon Nov 08 2021 Nikolai Kostrigin <nickel@altlinux.org> 8.0.27-alt1
- new version
  + (fixes: CVE-2021-2478, CVE-2021-2479, CVE-2021-2481, CVE-2021-3711)
  + (fixes: CVE-2021-22926, CVE-2021-35537, CVE-2021-35546, CVE-2021-35575)
  + (fixes: CVE-2021-35577, CVE-2021-35583, CVE-2021-35591, CVE-2021-35596)
  + (fixes: CVE-2021-35597, CVE-2021-35602, CVE-2021-35604, CVE-2021-35607)
  + (fixes: CVE-2021-35608, CVE-2021-35610, CVE-2021-35612, CVE-2021-35622)
  + (fixes: CVE-2021-35623, CVE-2021-35624, CVE-2021-35625, CVE-2021-35626)
  + (fixes: CVE-2021-35627, CVE-2021-35628, CVE-2021-35629, CVE-2021-35630)
  + (fixes: CVE-2021-35631, CVE-2021-35632, CVE-2021-35633, CVE-2021-35634)
  + (fixes: CVE-2021-35635, CVE-2021-35636, CVE-2021-35637, CVE-2021-35638)
  + (fixes: CVE-2021-35639, CVE-2021-35640, CVE-2021-35641, CVE-2021-35642)
  + (fixes: CVE-2021-35643, CVE-2021-35644, CVE-2021-35645, CVE-2021-35646)
  + (fixes: CVE-2021-35647, CVE-2021-35648, CVE-2021-36222)
- add mysql-shell alt-link-secret-store-login-path-with-ssl patch
- update alt-mysql_config-libs patch
- remove alt-powerpc-fix-longdouble-constexpr patch

* Fri Sep 24 2021 Egor Ignatov <egori@altlinux.org> 8.0.26-alt3
- enable mysql-router package
- add mysql-shell package
- remove obsolete alt-mysql_install_db.sh script

* Tue Sep 07 2021 Nikolai Kostrigin <nickel@altlinux.org> 8.0.26-alt2
- spec: fix packaging error for mysqlrouter logrotate script (closes: #40870)
- spec: fix man pages' packaging

* Fri Aug 06 2021 Nikolai Kostrigin <nickel@altlinux.org> 8.0.26-alt1
- new version
  + (fixes: CVE-2021-22901, CVE-2019-17543, CVE-2021-2417, CVE-2021-2389)
  + (fixes: CVE-2021-2390, CVE-2021-2429, CVE-2021-2356, CVE-2021-2385)
  + (fixes: CVE-2021-2339, CVE-2021-2352, CVE-2021-2399, CVE-2021-2370)
  + (fixes: CVE-2021-2440, CVE-2021-2354, CVE-2021-2402, CVE-2021-2342)
  + (fixes: CVE-2021-2357, CVE-2021-2367, CVE-2021-2412, CVE-2021-2383)
  + (fixes: CVE-2021-2384, CVE-2021-2387, CVE-2021-2444, CVE-2021-2410)
  + (fixes: CVE-2021-2418, CVE-2021-2425, CVE-2021-2426, CVE-2021-2427)
  + (fixes: CVE-2021-2437, CVE-2021-2441, CVE-2021-2422, CVE-2021-2424)
  + (fixes: CVE-2021-2372, CVE-2021-2374, CVE-2021-2340)
- update alt-client patch
- add alt-e2k-fixes patch(ilyakurdyakov@)
- add alt-powerpc-fix-longdouble-constexpr patch(egori@, ilyakurdyakov@)
  refer to #40641 for details

* Thu Jul 08 2021 Nikolai Kostrigin <nickel@altlinux.org> 8.0.25-alt2
- spec: add conditional BR: evaluation for RPC libs excluded from glibc
  for seamless backporting

* Wed May 19 2021 Nikolai Kostrigin <nickel@altlinux.org> 8.0.25-alt1
- new version

* Wed Apr 21 2021 Nikolai Kostrigin <nickel@altlinux.org> 8.0.24-alt1
- new version
  + (fixes: CVE-2020-1971, CVE-2020-28196, CVE-2021-2144, CVE-2021-2146)
  + (fixes: CVE-2021-2154, CVE-2021-2160, CVE-2021-2162, CVE-2021-2164)
  + (fixes: CVE-2021-2166, CVE-2021-2169, CVE-2021-2170, CVE-2021-2171)
  + (fixes: CVE-2021-2172, CVE-2021-2174, CVE-2021-2178, CVE-2021-2179)
  + (fixes: CVE-2021-2180, CVE-2021-2193, CVE-2021-2194, CVE-2021-2196)
  + (fixes: CVE-2021-2201, CVE-2021-2202, CVE-2021-2203, CVE-2021-2208)
  + (fixes: CVE-2021-2212, CVE-2021-2213, CVE-2021-2215, CVE-2021-2217)
  + (fixes: CVE-2021-2226, CVE-2021-2230, CVE-2021-2232, CVE-2021-2278)
  + (fixes: CVE-2021-2293, CVE-2021-2298, CVE-2021-2299, CVE-2021-2300)
  + (fixes: CVE-2021-2301, CVE-2021-2304, CVE-2021-2305, CVE-2021-2307)
  + (fixes: CVE-2021-2308, CVE-2021-23841, CVE-2021-3449)
  + keyring utilities added
- spec: add mysql_keyring_encryption_test, mysql_migrate_keyring to
  server subpackage file section

* Tue Feb 09 2021 Nikolai Kostrigin <nickel@altlinux.org> 8.0.23-alt1
- new version

* Thu Dec 24 2020 Nikolai Kostrigin <nickel@altlinux.org> 8.0.22-alt2
- fix FTBFS against glibc 2.32 (Sun RPC is removed from glibc)
  + spec: add libtirpc-devel and rpcgen to BR:

* Mon Nov 02 2020 Nikolai Kostrigin <nickel@altlinux.org> 8.0.22-alt1
- new version
- remove upstreamed oracle-fix-charset-nullptr patch
- spec: add items to mysqlrouter file section

* Mon Aug 17 2020 Nikolai Kostrigin <nickel@altlinux.org> 8.0.21-alt1
- new version
- update alt-chroot patch

* Tue May 26 2020 Nikolai Kostrigin <nickel@altlinux.org> 8.0.20-alt2
- add add oracle-fix-charset-nullptr patch
  + refer to https://bugs.launchpad.net/ubuntu/+source/mysql-8.0/+bug/1877504

* Tue Apr 28 2020 Nikolai Kostrigin <nickel@altlinux.org> 8.0.20-alt1
- new version
  + (fixes: CVE-2019-15601, CVE-2020-2780, CVE-2020-2804, CVE-2020-2760)
  + (fixes: CVE-2020-2893, CVE-2020-2895, CVE-2020-2898, CVE-2020-2903)
  + (fixes: CVE-2020-2896, CVE-2020-2765, CVE-2020-2892, CVE-2020-2897)
  + (fixes: CVE-2020-2923, CVE-2020-2924, CVE-2020-2901, CVE-2020-2928)
  + (fixes: CVE-2020-2904, CVE-2020-2925, CVE-2020-2759, CVE-2020-2763)
  + (fixes: CVE-2020-2812, CVE-2020-2926, CVE-2020-2921, CVE-2020-2930)
- spec: fix bogus dates and trailing space in changelog
- update alt-chroot patch
- update alt-client patch
- solve unpackaged files warnings

* Fri Apr 17 2020 Nikolai Kostrigin <nickel@altlinux.org> 8.0.19-alt2
- spec: add explicit conflicts between MySQL and mariadb subpackages
  to fix MySQL-server biarch package installation failure with mariadb
  preinstalled

* Sun Jan 26 2020 Nikolai Kostrigin <nickel@altlinux.org> 8.0.19-alt1
- new version
- spec: switch to strict dependencies
- update alt-client patch

* Fri Dec 06 2019 Nikolai Kostrigin <nickel@altlinux.org> 8.0.18-alt1
- new version
- update patches: chroot, alt-disable-run-libmysql_api_test
- remove obsolete alt-aarch64-lib64 patch
- spec: switch to system libprotobuf-lite; add respective BR's

* Thu Aug 08 2019 Nikolai Kostrigin <nickel@altlinux.org> 8.0.17-alt1
- new version
- update patches: chroot, load_defaults

* Thu Jun 13 2019 Nikolai Kostrigin <nickel@altlinux.org> 8.0.16-alt1
- new version (DB upgrade function was moved from client program to server)
- chroot patch updated
- spec: update warning message on new DB upgrade behaviour
  + change owner of mysql_upgrade_info file to mysqld user
    to enable flawless upgrade

* Wed May 29 2019 Nikolai Kostrigin <nickel@altlinux.org> 8.0.15-alt2
- fix chrooted daemonization in SysVinit systems (closes: #36856)
- move mysql_config manual to devel package

* Tue Feb 05 2019 Nikolai Kostrigin <nickel@altlinux.org> 8.0.15-alt1
- new version
- replace PreReq with Requires(pre)

* Thu Nov 15 2018 Nikolai Kostrigin <nickel@altlinux.org> 8.0.13-alt1
- new version
- update patches: chroot, client, load_defaults, mysql_config-libs

* Mon Oct 15 2018 Nikolai Kostrigin <nickel@altlinux.org> 5.7.23-alt3
- remove ubt
- fix build by removing libwrap dependency

* Thu Sep 13 2018 Nikolai Kostrigin <nickel@altlinux.org> 5.7.23-alt2
- fix mysqld init script charset initialization sequence (closes: #35298)
- move tmpfiles to /run/mysqld (rider@)

* Mon Sep 03 2018 Anton Farygin <rider@altlinux.ru> 5.7.23-alt1
- 5.7.23
- removed old and unused trigger with execution of the mysql_upgrade

* Mon Jul 09 2018 Nikolai Kostrigin <nickel@altlinux.org> 5.7.22-alt1
- 5.7.22
- new version (some bug fixes)

* Fri Jun 08 2018 Aleksei Nikiforov <darktemplar@altlinux.org> 5.7.21-alt8
- NMU: updated provides (Closes: #35004).

* Wed May 30 2018 Nikolai Kostrigin <nickel@altlinux.org> 5.7.21-alt7
- fix chrooted mysqld operation under SysVinit

* Tue May 29 2018 Nikolai Kostrigin <nickel@altlinux.org> 5.7.21-alt6
- modify chroot control facility (combine server and client setup)
- fix unowned dir /etc/my.cnf.server (closes: #32229)

* Thu May 24 2018 Nikolai Kostrigin <nickel@altlinux.org> 5.7.21-alt5
- fix installation with preinstalled maria-db (conflict mariadb-server-control)
- add database upgrade warning message to post install scripts
- fixed typo in initscript (thanks to rider@)

* Thu May 10 2018 Nikolai Kostrigin <nickel@altlinux.org> 5.7.21-alt4
- enable backport to p8 (merge commit history)

* Wed May 09 2018 Nikolai Kostrigin <nickel@altlinux.org> 5.7.21-alt3
- rebuild with ubt

* Fri Mar 23 2018 Nikolai Kostrigin <nickel@altlinux.org> 5.7.21-alt2
- 5.7.21
- update chroot patch

* Thu Feb 15 2018 Alexey Shabalin <shaba@altlinux.ru> 5.7.21-alt1
- 5.7.21
- sync patches, configs, scripts with mariadb

* Mon Jul 24 2017 Denis Medvedev <nbr@altlinux.org> 5.5.57-alt1
- 5.5.57 (Fixes: CVE-2017-3653, CVE-2017-3651, CVE-2017-3652, CVE-2017-3648, CVE-2017-3641, CVE-2017-3636, CVE-2017-3635)
- Fixes various memory and pointer mishandlings.

* Mon Apr 03 2017 Anton V. Boyarshinov <boyarsh@altlinux.org> 5.5.54-alt1
- 5.5.54 (Fixes: CVE-2017-3318, CVE-2017-3317, CVE-2017-3313, CVE-2017-3312, CVE-2017-3291, CVE-2017-3265, CVE-2017-3258, CVE-2017-3244, CVE-2017-3243, CVE-2017-3238)

* Thu Nov 17 2016 Anton Farygin <rider@altlinux.ru> 5.5.53-alt2
- disabled secure_file_priv in default cofiguration because still used
  chrooted environment (/var/lib/mysql) (closes: #32758)

* Wed Nov 02 2016 Anton V. Boyarshinov <boyarsh@altlinux.org> 5.5.53-alt1
- 5.5.53
- dh-1024 patch removed (2048 is upstream value now)

* Sat Sep 12 2015 Michael Shigorin <mike@altlinux.org> 5.5.43-alt2
- added aarch64 support (glebfm@)

* Tue Apr 07 2015 Michael Shigorin <mike@altlinux.org> 5.5.43-alt1
- 5.5.43

* Tue Feb 03 2015 Michael Shigorin <mike@altlinux.org> 5.5.42-alt1
- 5.5.42
  + dropped texinfo pages (missing now)

* Sat Jun 08 2013 Michael Shigorin <mike@altlinux.org> 5.5.32-alt1
- 5.5.32

* Mon Apr 01 2013 Michael Shigorin <mike@altlinux.org> 5.5.30-alt3
- made subpackages with client libraries and devel headers optional,
  turned these off by default since mariadb provides them and looks
  more maintainable based on current consensus (closes: #28676)
- dropped explicit library requirements (set-versions should suffice)

* Mon Mar 04 2013 Michael Shigorin <mike@altlinux.org> 5.5.30-alt2
- fixed chrooted configuration (closes: #28630)

* Tue Feb 05 2013 Michael Shigorin <mike@altlinux.org> 5.5.30-alt1
- 5.5.30

* Sun Dec 23 2012 Michael Shigorin <mike@altlinux.org> 5.5.29-alt1
- 5.5.29
- added is_prefix, scramble symbols to libmysqlclient18
  for better compatibility with the one from mariadb
  (also needed by DBD::mysql and hydra, correspondingly)
- increased DH key length from 512 to 1024 bits (thanks, fedora)

* Tue Oct 23 2012 Michael Shigorin <mike@altlinux.org> 5.5.28-alt6
- applied several more fedora patches

* Tue Oct 23 2012 Michael Shigorin <mike@altlinux.org> 5.5.28-alt5
- added forgotten complimentary libmysqlclient patch from fedora
- libmysqlclient18 -> libmysqlclient-devel dependency expunged

* Thu Oct 18 2012 Michael Shigorin <mike@altlinux.org> 5.5.28-alt4
- added library versioning from fedora (thx ldv@ and rpmsodiff)

* Sun Oct 14 2012 Michael Shigorin <mike@altlinux.org> 5.5.28-alt3
- added Conficts: libmariadb*

* Thu Oct 11 2012 Michael Shigorin <mike@altlinux.org> 5.5.28-alt2
- fixed one-byte postun trigger thinko (included current version)

* Thu Oct 11 2012 Michael Shigorin <mike@altlinux.org> 5.5.28-alt1
- 5.5.28 (closes: #27016)
  + NB: innodb is builtin *again*, please pay attention to my.cnf
- use innodb_file_per_table (closes: #27072)
- fixed charset handling in initscript (closes: #26817)
- implemented extendedstatus in initscript (closes: #7719)
- implemented basic control facility (lnkvisitor@)

* Mon Jun 18 2012 Dmitriy Kulik <lnkvisitor@altlinux.org> 5.5.25-alt1
- Test build Mysql 5.5.25

* Mon May 07 2012 Michael Shigorin <mike@altlinux.org> 5.1.63-alt1
- 5.1.63

* Fri Mar 23 2012 Michael Shigorin <mike@altlinux.org> 5.1.62-alt1
- 5.1.62
- /dev/urandom tweaks
- spec cleanup

* Wed Mar 21 2012 Michael Shigorin <mike@altlinux.org> 5.1.61-alt2
- create /dev/urandom in chroot so SSL support actually works;
  thanks naf@ (closes: #27100)

* Thu Jan 12 2012 Michael Shigorin <mike@altlinux.org> 5.1.61-alt1
- 5.1.61

* Fri Dec 30 2011 Michael Shigorin <mike@altlinux.org> 5.1.60-alt2
- please note that 5.1.50-alt1 introduced modular InnoDB support
  thus the plugin must be loaded if it's supposed to be used

* Wed Nov 23 2011 Vitaly Kuznetsov <vitty@altlinux.ru> 5.1.60-alt1
- 5.1.60

* Tue Sep 20 2011 Vitaly Kuznetsov <vitty@altlinux.ru> 5.1.59-alt1
- 5.1.59

* Wed Jul 06 2011 Vitaly Kuznetsov <vitty@altlinux.ru> 5.1.58-alt1
- 5.1.58

* Tue May 10 2011 Vitaly Kuznetsov <vitty@altlinux.ru> 5.1.57-alt1
- 5.1.57

* Fri Mar 18 2011 Vitaly Kuznetsov <vitty@altlinux.ru> 5.1.56-alt4
- make mysqld plugins usable (ALT #25248)

* Thu Mar 17 2011 Alexey Tourbin <at@altlinux.ru> 5.1.56-alt3
- hack around __cxa_pure_virtual issue

* Thu Mar 17 2011 Alexey Tourbin <at@altlinux.ru> 5.1.56-alt2
- built with OpenSSL instead of bunled yaSSL
- mysql_config: disabled dependency on libssl-devel

* Wed Mar 09 2011 Vitaly Kuznetsov <vitty@altlinux.ru> 5.1.56-alt1
- 5.1.56

* Wed Feb 09 2011 Vitaly Kuznetsov <vitty@altlinux.ru> 5.1.55-alt1
- 5.1.55

* Tue Nov 02 2010 Vitaly Kuznetsov <vitty@altlinux.ru> 5.1.52-alt1
- 5.1.52

* Tue Sep 28 2010 Vitaly Kuznetsov <vitty@altlinux.ru> 5.1.51-alt1
- 5.1.51

* Mon Sep 27 2010 Vitaly Kuznetsov <vitty@altlinux.ru> 5.1.50-alt6
- upgrade old my.cnf more gracefully (closes #24165)

* Mon Sep 27 2010 Anton Farygin <rider@altlinux.ru> 5.1.50-alt5
- added my_compiler.h for build with my_global.h

* Thu Sep 23 2010 Vitaly Kuznetsov <vitty@altlinux.ru> 5.1.50-alt4
- remove unsupported --skip-bdb from /usr/sbin/mysql_migrate

* Wed Sep 22 2010 Vitaly Kuznetsov <vitty@altlinux.ru> 5.1.50-alt3
- remove unsupported options from /usr/sbin/mysql_install_db

* Wed Sep 22 2010 Vitaly Kuznetsov <vitty@altlinux.ru> 5.1.50-alt2
- Provide/Oblosete libMySQL5.1{-devel,-devel-static} (closes #24134)

* Fri Sep 17 2010 Vitaly Kuznetsov <vitty@altlinux.ru> 5.1.50-alt1
- 5.1.50

* Mon Jan 25 2010 Anton Farygin <rider@altlinux.ru> 5.0.89-alt1
- new version (closes #18943)
- fixed CVE-2009-2446 from upstream (closes #20724)
- setup utf8 encoding instead of latin1 by default (closes #12390)
- include C99 aliasing violation patch from mythtv (closes #22452)
- removed username-length patch
- wait for mysqld shutdown (closes #22234)
- don't run initial setup mysql database if mysql.user table already exists

* Mon Jun 29 2009 L.A. Kostis <lakostis@altlinux.ru> 5.0.83-alt2
- Security fixes:
  + CVE-2008-4456: potential XSS in HTML output (closes #19843).
- Remove obsoleted macros.

* Thu Jun 25 2009 L.A. Kostis <lakostis@altlinux.ru> 5.0.83-alt1
- 5.0.83.
- Remove obsoleted macros.
- Disabled patch20,patch22, updated htmlhelp to revision 15415.

* Wed May 13 2009 L.A. Kostis <lakostis@altlinux.ru> 5.0.81-alt1
- 5.0.81.
- Update htmlhelp to revision 14892.

* Sun May 03 2009 L.A. Kostis <lakostis@altlinux.ru> 5.0.77-alt1
- 5.0.77.
- Update htmlhelp to revision 14789.
- Remove obsoleted patches.

* Sun Jan 18 2009 L.A. Kostis <lakostis@altlinux.ru> 5.0.75-alt1
- 5.0.75.
- Package some packages as noarch.
- Change htmlhelp package group to Documentation.
- Update htmlhelp to revision 13252.

* Fri Nov 21 2008 L.A. Kostis <lakostis@altlinux.ru> 5.0.67-alt2
- Bugfix build.
- Remove deprecated %%post_ldconfig/%%postun_ldconfig.
- Added patches:
  + mysql-5.0.68-BUG#37027: expire_logs_days and missing
    binlogs cause a crash !

* Tue Nov 11 2008 L.A. Kostis <lakostis@altlinux.ru> 5.0.67-alt1
- 5.0.67.
- rediffed patches.
- Applied patches from Debian unstable/Ubuntu intrepid:
  + mysqlhotcopy-invalid-dbtable.patch: fix broken security fix.
  + upstream_bug_23921: Fixes random build failures.
  + scripts__mysql_config__libs: Removes unnecessary library dependencies.
- Applied patch from Gentoo:
  + ltmain.patch: fix build with recent automake.

* Sun Sep 14 2008 Dmitry V. Levin <ldv@altlinux.org> 5.0.51-alt3.a
- Build for Sisyphus.

* Wed Sep 10 2008 Dmitry V. Levin <ldv@altlinux.org> 5.0.51-alt2.a.M40.2
- mysql_install_db: Fixed typo (closes: #15924).
- Reduced rpm macros abuse in specfile.
- Updated reference manual.

* Sat May 31 2008 Dmitry V. Levin <ldv@altlinux.org> 5.0.51-alt2.a.M40.1
- Fixed build for 4.0 branch.

* Sun Mar 16 2008 L.A. Kostis <lakostis@altlinux.ru> 5.0.51-alt2.a
- 5.0.51a.
- Security fixes:
  + CVE-2008-0226, CVE-2008-0227 (Three vulnerabilities in yaSSL versions 1.7.5
    that could lead to a server crash or execution of unauthorized code.)
  + ALTER VIEW retained the original DEFINER value, even when altered by
    another user, which could allow that user to gain the access rights of the
    view (MySQL #29908).
- Add glibc-locales to -server deps (ALT #13909 #14731).
- Make links to mysqld_safe for backwards compatibility (ALT #14863).
- Update html documentation to 10265 revsion.

* Tue Jan 01 2008 L.A. Kostis <lakostis@altlinux.ru> 5.0.51-alt1
- 5.0.51.
- Security fixes:
  + CVE-2007-5969 (RENAME TABLE System Table Overwrite Vulnerability)
  + CVE-2007-6303 CVE-2007-6304
    (Server Privilege Escalation And Denial Of Service Vulnerabilities)
- Update html documentation to 9232 revision.

* Thu Aug 09 2007 L.A. Kostis <lakostis@altlinux.ru> 5.0.46-alt2
- fix a typo in alt-mysql_install_db.patch.

* Mon Aug 06 2007 L.A. Kostis <lakostis@altlinux.ru> 5.0.46-alt1
- 5.0.46.
- Update -alt-install-db.patch.
- Update -alt-username-length patch.
- Update documentation to 7319 revision.

* Wed Jun 20 2007 L.A. Kostis <lakostis@altlinux.ru> 5.0.42-alt1
- 5.0.42.

* Mon May 28 2007 L.A. Kostis <lakostis@altlinux.ru> 5.0.41-alt1
- 5.0.41 release.
- Fix CVE-2007-2583 DoS (Failure to Handle Exceptional Conditions).
- Added patches from BK:
  + BUG#28337 (NOT EXISTS with GROUP BY behaves different in 5.0.40).
- Update ALTLinux patches:
  + install-db patch.
  + username-length patch.
- Updated html help (to 6552 revision).
- Allow custom nice setting for mysqld (fix ALT #10941).
- Added mysqld-multi (fix ALT #5715).
- Added several files for -server and client.

* Sun Feb 11 2007 L.A. Kostis <lakostis@altlinux.ru> 5.0.34-alt1
- 5.0.34 release.
- update html help (to 4891 revision).
- Fix db_install in hasher (closes #10788).
- Fix charset detection routes in init.d script.
- Update install-db patch.
- Remove obsoleted patches.

* Sat Dec 30 2006 L.A. Kostis <lakostis@altlinux.ru> 5.0.30-alt0.1
- Unofficial 5.0.30 release (use Debian sources).
- Use Docs from previous 5.0.27-GA release.
- Fix SSL docs install.

* Fri Dec 29 2006 ALT QA Team Robot <qa-robot@altlinux.org> 5.0.27-alt1.1
- Rebuilt due to libcrypto.so.4 -> libcrypto.so.6 soname change.

* Thu Nov 02 2006 L.A. Kostis <lakostis@altlinux.ru> 5.0.27-alt1
- 5.0.27 release;
- Added patches:
  + db-4.1.24-disable-pthreadsmutexes.patch: fix NPTL issues
    (found in Mandriva package);
  + mysql-5.0.15-disable-pthreadsmutexes.patch: fix NPTL issues
    (found in Mandriva package);
  + mysql-5.0.27-alt-username-length.patch: add custom username-length
    (5.0 backport of BUG#16553) and README.ALT-ru_RU.UTF-8 about incompatible
    changes introduced by this patch;
- Add html documentation from http://dev.mysql.com/docs.

* Sat Aug 26 2006 LAKostis <lakostis at altlinux.org> 5.0.24-alt2
- fix libmysqlclient ABI breakage introduced in 5.0.24 (see
  http://bugs.mysql.com/bug.php?id=21543 for details).

* Wed Aug 09 2006 LAKostis <lakostis at altlinux.org> 5.0.24-alt1
- 5.0.24 release.

* Thu Jun 01 2006 LAKostis <lakostis at altlinux.ru> 5.0.22-alt1
- 5.0.22.
- Security fix of SQL-injection multibyte encoding processing.

* Wed May 10 2006 LAKostis <lakostis at altlinux.ru> 5.0.21-alt1
- 5.0.21.
- Remove bk patches (merged to upstream).
- Update install_db patch.
- Update -no-atomic patch.
- Remove tinfo patch (http://bugs.mysql.com/bug.php?id=18912).
- Security fixes:
  + CVE-2006-1516;
  + CVE-2006-1517;
  + CVE-2006-1518.

* Fri Apr 14 2006 LAKostis <lakostis at altlinux.ru> 5.0.20-alt1
- 5.0.20.
- Add mysql_upgrade trigger/script for proper 4.x -> 5.0 upgrade.
- Added some fixing patches from upcoming 5.0.21:
  + BUG#16281 (Multi-table update failing to change matched rows).
  + BUG#18830 (incompatibility new libraries with old server).
- Removed obsoleted patches.

* Sun Apr 09 2006 LAKostis <lakostis at altlinux.ru> 5.0.18-alt2
- Added patches:
  + BUG#15719 fix (see #9348 for details);
  + BUG#17667 (aka CVE-2006-0903) fix;

* Thu Feb 23 2006 LAKostis <lakostis at altlinux.ru> 5.0.18-alt1.4
- fix #9135;
- fix debug switch.
- fix non-static build switch.

* Sun Feb 12 2006 LAKostis <lakostis at altlinux.ru> 5.0.18-alt1.3
- fix bogus vars in init.d script.
- add skip-bdb only for x86_64.

* Tue Feb 07 2006 LAKostis <lakostis at altlinux.ru> 5.0.18-alt1.2
- fix alt-chroot patch.
- fix init.d script and add /etc/sysconfig/mysqld entry.

* Sun Feb 05 2006 LAKostis <lakostis at altlinux.ru> 5.0.18-alt1.1
- remove chroot patch. Need to rework!
- disable ssl support.
- fix ssl switch.

* Wed Feb 01 2006 LAKostis <lakostis at altlinux.ru> 5.0.18-alt1
- release for Sisyphus;
- cleanup patches.

* Thu Jan 26 2006 LAKostis <lakostis at altlinux.ru> 5.0.18-alt0.1
- jump to 5.0.18.
- update patches from Fedora.
- update create_db patch.
- update defaults patch, add DATADIR to config_search path.
- add old_passwords=1 for compatibility with old clients.
- disable log queries by default.
- disable bdb support (for AMD64/x86 see comment in my.cnf).
- disable -static builds by default.

* Tue Jan 17 2006 LAKostis <lakostis at altlinux.ru> 4.1.16-alt0.1
- 4.1.16.

* Sun Dec 25 2005 LAKostis <lakostis at altlinux.ru> 4.1.14-alt0.5
- remove chroot build switch.

* Sun Nov 20 2005 LAKostis <lakostis at altlinux.ru> 4.1.14-alt0.4
- fix chroot config handling.

* Sat Sep 17 2005 LAKostis <lakostis at altlinux.ru> 4.1.14-alt0.3
- 4.1.14;
- FIXME - need rework chroot patch for proper charset handling;
- add isam support for old db installs.
- add x86_64 patches from RH and Annvix;
- add non-chroot build switch;
- remove doc package.

* Thu Mar 24 2005 Kachalov Anton <mouse@altlinux.ru> 4.0.24-alt1
- 4.0.24

* Wed Oct 20 2004 Kachalov Anton <mouse@altlinux.ru> 4.0.21-alt1
- 4.0.21
- don't kill other mysqld processes on service stop (#5371)

* Mon Jun 07 2004 Kachalov Anton <mouse@altlinux.ru> 4.0.20-alt1
- new version 4.0.20
- Added script mysqlhotcopy (#3365)
- Merge -utils package with -server-perl
- fixed mysqld.init script (3rd time :)

* Wed Apr 28 2004 Kachalov Anton <mouse@altlinux.ru> 4.0.18-alt4
- Move mysqlaccess and mysqldumpslow scripts to new MySQL-utils package (#3964)

* Wed Mar 17 2004 Kachalov Anton <mouse@altlinux.ru> 4.0.18-alt3
- Added requires for MySQL-client for perl-CGI (#2359)

* Fri Feb 27 2004 Kachalov Anton <mouse@altlinux.ru> 4.0.18-alt2
- MySQL server crashes while running on systems with LDAP (#3729)

* Wed Feb 18 2004 Kachalov Anton <mouse@altlinux.ru> 4.0.18-alt1
- new version 4.0.18
- fixed mysqld.init script (Dmitry Vukolov <dav@altlinux.org>)

* Thu Dec 18 2003 Kachalov Anton <mouse@altlinux.ru> 4.0.17-alt1
- new version 4.0.17

* Fri Nov 28 2003 Kachalov Anton <mouse@altlinux.ru> 4.0.16-alt2
- fixed setting of default charset
- removed depreciated buildreqs

* Tue Nov 25 2003 Kachalov Anton <mouse@altlinux.ru> 4.0.16-alt1
- new version 4.0.16
- fixed Requires(post,preun) (#3155)
- Do not package .la files.

* Tue Sep 30 2003 Kachalov Anton <mouse@altlinux.ru> 4.0.15-alt2
- added mysql_migrate script for migration from 3.x to 4.0 version of MySQL
- mysql_install_db script fix (based on old ldv's script)

* Wed Sep 17 2003 Kachalov Anton <mouse@altlinux.ru> 4.0.15-alt1
- new version 4.0.15
- enabled charset conversion for more charsets

* Thu Jul 10 2003 Kachalov Anton <mouse@altlinux.ru> 4.0.13-alt1
- new version 4.0.13

* Fri Mar 21 2003 Dmitry V. Levin <ldv@altlinux.org> 3.23.56-alt3
- Fixed my.cnf migration support.

* Tue Mar 18 2003 Dmitry V. Levin <ldv@altlinux.org> 3.23.56-alt2
- Fixed build in environment without /proc.
- Fixed build without libncurses-devel.
- Updated buildrequires.
- server: handle default my.cnf migration.

* Tue Mar 18 2003 Dmitry V. Levin <ldv@altlinux.org> 3.23.56-alt1
- Updated to 3.23.56, redone few patches.

* Tue Mar 11 2003 Dmitry V. Levin <ldv@altlinux.org> 3.23.55-alt3
- load_defaults: do not process untrusted files if executed by root.

* Mon Mar 10 2003 Dmitry V. Levin <ldv@altlinux.org> 3.23.55-alt2
- Packaged %%ROOT/my.cnf, owned by root and available to root only,
  to avoid mysql->root possible privilege escalation described by
  Gufino in his Bugtraq posting:
  http://www.securityfocus.com/archive/1/314391
- Changed /etc/my.cnf permissions from 0600 to 0644.
  Check your /etc/my.cnf file and move all sensitive data out there.
- Updated comment in logrotate script, thanks to discussion in
  Sisyphus mailing list:
  http://www.altlinux.ru/pipermail/sisyphus/2003-February/039434.html

* Tue Jan 28 2003 Dmitry V. Levin <ldv@altlinux.org> 3.23.55-alt1
- Updated to 3.23.55.
- Applied docs build fixes from Lenz Grimmer.

* Fri Dec 13 2002 Dmitry V. Levin <ldv@altlinux.org> 3.23.54-alt2
- mysqlbug: fixed contact email address.

* Thu Dec 12 2002 Dmitry V. Levin <ldv@altlinux.org> 3.23.54-alt1
- Updated to 3.23.54.
- Updated chroot patch to new version.
- Added reservedwords.texi (lost in new version).
- Updated interpackage dependencies.
- Adjusted perl dependencies.

* Tue Dec 03 2002 Stanislav Ievlev <inger@altlinux.ru> 3.23.53-alt2
- added server-perl subpackage, to reduce deps on perl of server

* Tue Oct 15 2002 Dmitry V. Levin <ldv@altlinux.org> 3.23.53-alt1
- 3.23.53
- Better debugging support.

* Mon Sep 16 2002 Dmitry V. Levin <ldv@altlinux.org> 3.23.52-alt1
- 3.23.52
- Ensure tzset(3) is called before chroot(2).
- Removed %%_sysconfdir/localtime from %%ROOT chroot.
- Use subst instead of perl for text substitution.
- Linked with readline-4.3.
- Built with gcc-3.2.

* Wed Jul 03 2002 Dmitry V. Levin <ldv@altlinux.org> 3.23.51-alt2
- Patched to link with libtinfo.

* Fri Jun 14 2002 Dmitry V. Levin <ldv@altlinux.org> 3.23.51-alt1
- 3.23.51
- Fixed typo in safe_mysqld.
- Removed aggressive optimization.

* Sat Apr 27 2002 Dmitry V. Levin <ldv@alt-linux.org> 3.23.50-alt1
- 3.23.50

* Wed Apr 17 2002 Dmitry V. Levin <ldv@alt-linux.org> 3.23.49-alt5
- Fixed recent fix.

* Tue Apr 16 2002 Dmitry V. Levin <ldv@alt-linux.org> 3.23.49-alt4
- Updated chroot (fixed permissions, added NIS/NIS+ support).

* Mon Apr 08 2002 Dmitry V. Levin <ldv@alt-linux.org> 3.23.49-alt3
- Added my_dir.h to libMySQL-devel (#0000701).

* Thu Feb 21 2002 Dmitry V. Levin <ldv@alt-linux.org> 3.23.49-alt2
- Added %%ROOT/dev removal from existing configurations.
- Dropped mysql.chroot.log script (unneeded anymore).

* Wed Feb 20 2002 Dmitry V. Levin <ldv@alt-linux.org> 3.23.49-alt1
- 3.23.49.
- Removed /dev from %ROOT.
- Fixed server %%post/%%preun scripts (#0000324).

* Fri Jan 04 2002 Dmitry V. Levin <ldv@alt-linux.org> 3.23.47-alt1
- 3.23.47.

* Thu Dec 13 2001 Dmitry V. Levin <ldv@alt-linux.org> 3.23.46-alt2
- Made gif2png conversion configurable.
- Automatically regenerated buildrequires.

* Mon Dec 03 2001 Dmitry V. Levin <ldv@alt-linux.org> 3.23.46-alt1
- 3.23.46

* Mon Nov 26 2001 Dmitry V. Levin <ldv@alt-linux.org> 3.23.45-alt1
- 3.23.45
- Fixed relocation of libmysqlclient* libraries (#0000145).
- Split html documentation (#0000179).
- Added png pictures to html documentation subpackage.

* Sun Nov 04 2001 Dmitry V. Levin <ldv@alt-linux.org> 3.23.44-alt1
- 3.23.44

* Wed Oct 10 2001 Dmitry V. Levin <ldv@altlinux.ru> 3.23.43-alt1
- 3.23.43
- Patched scripts in MySQL-bench to make them functional (mdk).

* Fri Sep 21 2001 Dmitry V. Levin <ldv@altlinux.ru> 3.23.42-alt1
- 3.23.42
- Updated interpackage dependencies.
- Built with internal db-3.2.9a.

* Fri Apr 27 2001 Dmitry V. Levin <ldv@altlinux.ru> 3.23.33-ipl8mdk
- Fixed mysqld_wrapper to handle server shutdown correctly.
- Relocated mysql_install_db from %%_bindir to %%_sbindir/
- Updated mysql_install_db to work with chrooted environments.

* Thu Apr 26 2001 Dmitry V. Levin <ldv@altlinux.ru> 3.23.33-ipl7mdk
- Fixed (finally?) server %%postin script to handle recent database move.

* Wed Apr 25 2001 Dmitry V. Levin <ldv@altlinux.ru> 3.23.33-ipl6mdk
- Fixed (again) server %%postin script to handle recent database move.
- Updated PreReqs for server subpackage.

* Tue Apr 24 2001 Dmitry V. Levin <ldv@altlinux.ru> 3.23.33-ipl5mdk
- Updated %%postin script to handle recent database move.

* Sat Apr 21 2001 Alexander Bokovoy <ab@avilink.net> 3.23.33-ipl4mdk
- Fixed bug in datadir handling for chrooted environments.
- MySQL databases moved to $chrootdir/db/
- libMySQL-devel has been transformed to libMySQL-devel and libMySQL-devel-static
- mysql_config has been changed to reflect libMySQL-devel splitting:
    + it returns $libs set to shared ones only when libMySQL-devel-static not installed

* Tue Feb 27 2001 Dmitry V. Levin <ldv@fandra.org> 3.23.33-ipl3mdk
- Fixed dependencies for server subpackage (added PreReqs).
- Moved %%_bindir/my_print_defaults utility back to client subpackage.
- Moved texinfo documentation back to client subpackage.
- Fixed %%post/%%preun scripts for proper texinfo documentation (un)installation.

* Sat Feb 24 2001 Alexander Bokovoy <ab@avilink.net> 3.23.33-ipl2mdk
- Proper distribution of utilites along packages
- Fixed texinfo documentation
- Fixed dependencies

* Thu Feb 15 2001 Dmitry V. Levin <ldv@fandra.org> 3.23.33-ipl1mdk
- 3.23.33
- Rewritten startup scripts.
- Ported to new chrooted scheme.
- Changed address for bug reports to devel@alt-linux.org.

* Fri Feb 09 2001 Dmitry V. Levin <ldv@fandra.org> 3.23.32-ipl6mdk
- Libification.
- Fixed texinfo documentation.
- Client: added readline expansion for all symbols.

* Thu Feb 01 2001 Alexander Bokovoy <ab@avilink.net> 3.23.32-ipl5mdk
- New version with correct db3

* Sat Dec 30 2000 Alexander Bokovoy <ab@avilink.net> 3.23.29-ipl4mdk
- MySQL-devel depends on MySQL-shared, not MySQL-client
- Syntax error in mysql_install_db fixed

* Sun Dec 24 2000 Alexander Bokovoy <ab@avilink.net> 3.23.29-ipl3mdk
- Update to 3.23.29
- Rebuild with db3-3.2.3e

* Sun Dec 17 2000 Alexander Bokovoy <ab@avilink.net> 3.23.28-ipl2mdk
- Duplication of files in MySQL/MySQL-Client fixed
- mysql_config moved to MySQL-shared
- Various programs from MySQL package require DBI and DBD::mysql perl modules,
  dependencies fixed
- mysqlbug redirects bug reports to devel@linux.iplabs.ru mailing list
- MyISAM RAID type enabled by default

* Sat Dec 16 2000 Alexander Bokovoy <ab@avilink.net> 3.23.28-ipl1mdk
- Updated to 3.23.28
- SPEC file cleaned and uses now IPL rules
- Russian translations added
- Transactions support with BDB tables
- Bench package now requires perl-DBD-mysql instead of perl-Mysql
- Init script has new status command which displays pids of mysqld processes
- Various C++ fixes against g++ 2.96

* Thu Nov 16 2000 Mikhail Zabaluev <mookid@sigent.ru> 3.23.27-1mdk_mhz
- Updated to 3.23.27
- --with-extra-charsets=all, because we need Cyrillic
- made sure that readline is external
- macroized install-info
- mandrakized init script
- custom logrotate config to rotate *.err logs

* Sat Sep 02 2000 Jean-Michel Dault <jmdault@mandrakesoft.com> 3.23.23-1mdk
- Updated to 3.23.23 to correct php segfaults
- Added separate libmysql_r directory; now both a threaded
  and non-threaded library is shipped.

* Wed Aug 09 2000 Jean-Michel Dault <jmdault@mandrakesoft.com> 3.23.22-2mdk
- Put libmysqlclient.so in devel package

* Mon Aug 07 2000 Jean-Michel Dault <jmdault@mandrakesoft.com> 3.23.22-1mdk
- Updated to 3.23.22
  (this is a beta version, but starting from 3.23.19, the license is
   GPL, so we prefer the beta to the non-GPL stable tree)
- Macroize
- Merged with the spec from David Axmark <davida@mysql.com>
  :Added the support-files/my-example.cnf to the docs directory.
  :Removed devel dependency on base since it is about client
   development.
  :The --enable-assembler switch is now automatically disables on
   platforms there assembler code is unavailable. This should allow
   building this RPM on non i386 systems.

* Tue May 16 2000 Chmouel Boudjnah <chmouel@mandrakesoft.com> 3.22.32-6mdk
- Recompile with egcs on alpha.

* Tue Apr 18 2000 Pixel <pixel@mandrakesoft.com> 3.22.32-5mdk
- disable starting of mysql while in install

* Thu Apr 06 2000 Jean-Michel Dault <jmdault@mandrakesoft.com> 3.22.32-4mdk
- fix bench perms

* Thu Apr 06 2000 Jean-Michel Dault <jmdault@mandrakesoft.com> 3.22.32-3mdk
- cleaned spec file

* Mon Apr 03 2000 Jean-Michel Dault <jmdault@mandrakesoft.com> 3.22.32-2mdk
- new group

* Sun Feb 27 2000 Jean-Michel Dault <jmdault@netrevolution.com> 3.22.32-1mdk
- updated to 3.22.32 - security updates

* Wed Jan 19 2000 Jean-Michel Dault <jmdault@netrevolution.com>
- updated to 3.22.30

* Mon Jan  3 2000 Jean-Michel Dault <jmdault@netrevolution.com>
- final cleanup for Mandrake 7

* Mon Jan 3 2000 Jean-Michel Dault <jmdault@netrevolution.com>
- updated to 3.22.29

* Fri Dec 31 1999 Jean-Michel Dault <jmdault@netrevolution.com>
- rebuilt for Mandrake 7.0

* Sun Dec 12 1999 Jean-Michel Dault <jmdault@netrevolution.com>
- updated to 3.22.27

* Wed Sep 1 1999 Jean-Michel Dault <jmdault@netrevolution.com>
- put the shared libs in separate package
- fixed dependancies

* Thu Aug 19 1999 Jean-Michel Dault <jmdault@netrevolution.com>
- added fr locale
- Mandrake adaptations
- Solaris adaptations

* Mon Feb 22 1999 David Axmark <david@detron.se>
- Removed unportable cc switches from the spec file. The defaults can
  now be overridden with environment variables. This feature is used
  to compile the official RPM with optimal (but compiler version
  specific) switches.
- Removed the repetitive description parts for the sub rpms. Maybe add
  again if RPM gets a multiline macro capability.
- Added support for a pt_BR translation. Translation contributed by
  Jorge Godoy <jorge@bestway.com.br>.

* Wed Nov 4 1998 David Axmark <david@detron.se>
- A lot of changes in all the rpm and install scripts. This may even
  be a working RPM :-)

* Sun Aug 16 1998 David Axmark <david@detron.se>
- A developers changelog for MySQL is available in the source RPM. And
  there is a history of major user visible changed in the Reference
  Manual.  Only RPM specific changes will be documented here.
