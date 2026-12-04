%define _unpackaged_files_terminate_build 1

Name: dbus-java5
Version: 5.2.2
Release: alt1

Summary: Java D-Bus library
License: MIT
Group: Development/Java
URL: https://github.com/hypfvieh/dbus-java

Source0: %name-%version.tar.gz

BuildArch: noarch

BuildRequires(pre): rpm-macros-java
BuildRequires: maven-local
BuildRequires: dbus
BuildRequires: java-17-openjdk-devel
BuildRequires: mvn(ch.qos.logback:logback-classic)
BuildRequires: mvn(ch.qos.logback:logback-core)
BuildRequires: mvn(com.github.jnr:jnr-unixsocket)
BuildRequires: mvn(org.apache.maven.surefire:surefire-junit-platform)
BuildRequires: mvn(org.junit:junit-bom:pom:)
BuildRequires: mvn(org.junit.jupiter:junit-jupiter-api)
BuildRequires: mvn(org.junit.jupiter:junit-jupiter-engine)
BuildRequires: mvn(org.junit.jupiter:junit-jupiter-params)
BuildRequires: mvn(org.junit.platform:junit-platform-launcher)
BuildRequires: mvn(org.slf4j:slf4j-api:2)

%description
Java D-Bus bindings for communicating with desktop and system services.

%package core
Summary: Java D-Bus client library
Group: Development/Java

%description core
D-Bus protocol, client connections, proxies, service interfaces and messages.

%package transport-native-unixsocket
Summary: JDK UNIX domain socket transport for D-Bus
Group: Development/Java

%description transport-native-unixsocket
D-Bus transport provider for UNIX domain sockets using the standard Java API.

%package transport-jnr-unixsocket
Summary: JNR UNIX domain socket transport for D-Bus
Group: Development/Java

%description transport-jnr-unixsocket
D-Bus transport provider for UNIX domain sockets using the JNR socket library.

%package transport-tcp
Summary: TCP transport for D-Bus
Group: Development/Java

%description transport-tcp
D-Bus transport provider for TCP connections.

%package utils
Summary: Java D-Bus tools
Group: Development/Java

%description utils
Java utilities for querying and inspecting D-Bus services and generating
D-Bus interface definitions.

%package bom
Summary: Maven bill of materials for Java D-Bus
Group: Development/Java

%description bom
Maven dependency management for the Java D-Bus modules.

%prep
%setup -q

# Sisyphus lacks junixsocket-core 2.x and the OSGi sun.misc extension.
%pom_disable_module dbus-java-transport-junixsocket
%pom_disable_module dbus-java-osgi
# Upstream does not install sample code.
%pom_disable_module dbus-java-examples

%pom_remove_dep :dbus-java-transport-junixsocket dbus-java-tests
%pom_xpath_remove "//*[pom:id='junixsocket-tests']" dbus-java-tests

# Omit publishing, documentation, and developer checks.
%pom_remove_plugin :central-publishing-maven-plugin
%pom_remove_plugin :git-commit-id-maven-plugin
%pom_remove_plugin :maven-enforcer-plugin
%pom_remove_plugin :maven-checkstyle-plugin
%pom_remove_plugin :maven-source-plugin
%pom_remove_plugin :maven-javadoc-plugin

%pom_xpath_set pom:properties/pom:slf4j.version 2

%mvn_package :dbus-java-parent dbus-java-core
%mvn_package :dbus-java-tests __noinstall
%mvn_file :dbus-java-core %name/dbus-java-core
%mvn_file :dbus-java-utils %name/dbus-java-utils
%mvn_file :dbus-java-transport-jnr-unixsocket %name/dbus-java-transport-jnr-unixsocket
%mvn_file :dbus-java-transport-native-unixsocket %name/dbus-java-transport-native-unixsocket
%mvn_file :dbus-java-transport-tcp %name/dbus-java-transport-tcp

%build
dbus-uuidgen > machine-id
export DBUS_MACHINE_ID_LOCATION="$PWD/machine-id"
dbus-run-session -- %mvn_build -s -j

%install
%mvn_install

%files core -f .mfiles-dbus-java-core
%doc LICENSE
%dir %_javadir/%name

%files transport-native-unixsocket -f .mfiles-dbus-java-transport-native-unixsocket
%files transport-jnr-unixsocket -f .mfiles-dbus-java-transport-jnr-unixsocket
%files transport-tcp -f .mfiles-dbus-java-transport-tcp
%files utils -f .mfiles-dbus-java-utils
%files bom -f .mfiles-dbus-java-bom

%changelog
* Wed Dec 02 2026 Ivan Khanas <xeno@altlinux.org> 5.2.2-alt1
- Initial build for ALT.
