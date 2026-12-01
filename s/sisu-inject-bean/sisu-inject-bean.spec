%define _unpackaged_files_terminate_build 1

Name: sisu-inject-bean
Version: 2.6.0
Release: alt1

Summary: Legacy Sonatype Sisu bean injection wrapper
License: EPL-1.0
Group: Development/Java
URL: https://github.com/sonatype/sisu
VCS: https://github.com/sonatype/sisu.git

Source0: %name-%version.tar
Patch0: sisu-inject-bean-alt.patch

BuildArch: noarch

BuildRequires(pre): rpm-macros-java
BuildRequires: maven-local
BuildRequires: java-21-openjdk-devel
BuildRequires: mvn(org.sonatype.forge:forge-parent:pom:)
BuildRequires: mvn(org.apache.maven.plugins:maven-enforcer-plugin)
BuildRequires: mvn(org.apache.maven.plugins:maven-compiler-plugin)
BuildRequires: mvn(org.eclipse.sisu:org.eclipse.sisu.inject)
BuildRequires: mvn(org.sonatype.sisu:sisu-guice::no_aop:)
BuildRequires: mvn(com.google.guava:guava)
BuildRequires: mvn(aopalliance:aopalliance)
BuildRequires: mvn(org.ow2.asm:asm)
BuildRequires: mvn(javax.enterprise:cdi-api)
BuildRequires: mvn(org.slf4j:slf4j-api)
BuildRequires: mvn(org.slf4j:slf4j-simple)
BuildRequires: mvn(org.osgi:org.osgi.core)
BuildRequires: mvn(org.osgi:osgi.cmpn)
BuildRequires: mvn(junit:junit)
BuildRequires: mvn(org.testng:testng)

%description
Sisu Inject Bean is the legacy Sonatype bean-injection wrapper. It preserves
the org.sonatype.guice.bean API used by older Maven and IDE components.

%package -n sisu-inject-plexus
Summary: Legacy Sonatype Sisu Plexus injection wrapper
Group: Development/Java

%description -n sisu-inject-plexus
Legacy Sonatype Sisu Plexus injection wrapper.

%package -n sisu-parent
Summary: Sonatype Sisu parent POM
Group: Development/Java

%description -n sisu-parent
Sonatype Sisu parent POM.

%package -n sisu-inject-parent
Summary: Sonatype Sisu injection parent POM
Group: Development/Java

%description -n sisu-inject-parent
Sonatype Sisu injection parent POM.

%package -n sisu-inject-wrappers
Summary: Sonatype Sisu legacy wrappers parent POM
Group: Development/Java

%description -n sisu-inject-wrappers
Sonatype Sisu legacy wrappers parent POM.

%package javadoc
Summary: API documentation for Sonatype Sisu legacy wrappers
Group: Development/Documentation

%description javadoc
API documentation for Sonatype Sisu legacy wrappers.

%prep
%setup -q
%patch0 -p1
%mvn_package :sisu-inject-bean sisu-inject-bean
%mvn_package :sisu-inject-plexus sisu-inject-plexus
%mvn_package :sisu-parent sisu-parent
%mvn_package :sisu-inject sisu-inject-parent
%mvn_package org.sonatype.sisu.inject:wrappers sisu-inject-wrappers
%mvn_package :::sources: __noinstall

%build
# Animal Sniffer's Java 6 API check is NOT_RUN: its plugin is unavailable offline; compiler --release 8 enforces the Java 8 API boundary.
# The test-only Logback backend is omitted; its qualified replacement requires unavailable SLF4J 2.x. LogsTest remains enabled.
%mvn_build -s

%install
%mvn_install

%files -f .mfiles-sisu-inject-bean
%doc LICENSE.txt

%files -n sisu-inject-plexus -f .mfiles-sisu-inject-plexus
%doc LICENSE.txt

%files -n sisu-parent -f .mfiles-sisu-parent
%doc LICENSE.txt

%files -n sisu-inject-parent -f .mfiles-sisu-inject-parent
%doc LICENSE.txt

%files -n sisu-inject-wrappers -f .mfiles-sisu-inject-wrappers
%doc LICENSE.txt

%files javadoc -f .mfiles-javadoc
%doc LICENSE.txt

%changelog
* Mon Nov 30 2026 Ivan Khanas <xeno@altlinux.org> 2.6.0-alt1
- Initial build for ALT.
