%define _unpackaged_files_terminate_build 1

Name: h2
Version: 2.5.252
Release: alt3

Summary: Java SQL database engine
License: (MPL-2.0 or EPL-1.0) and Apache-2.0
Group: Development/Java
URL: https://h2database.com
VCS: https://github.com/h2database/h2database.git

Source: %name-%version.tar
Patch: h2-system.patch

BuildArch: noarch
BuildRequires(pre): rpm-macros-java
BuildRequires: rpm-build-java
BuildRequires: java-21-openjdk-devel
BuildRequires: maven-local
BuildRequires: mvn(org.codehaus.mojo:build-helper-maven-plugin)
BuildRequires: mvn(javax.servlet:javax.servlet-api)
BuildRequires: mvn(jakarta.servlet:jakarta.servlet-api:5.0.0)
BuildRequires: mvn(org.apache.lucene:lucene-core)
BuildRequires: mvn(org.apache.lucene:lucene-analysis-common)
BuildRequires: mvn(org.apache.lucene:lucene-queryparser)
BuildRequires: mvn(org.slf4j:slf4j-api)
BuildRequires: mvn(org.slf4j:slf4j-nop)
BuildRequires: mvn(org.osgi:org.osgi.core)
BuildRequires: mvn(org.osgi:osgi.cmpn)
BuildRequires: mvn(org.locationtech.jts:jts-core)
BuildRequires: mvn(org.postgresql:postgresql)
BuildRequires: mvn(org.junit.jupiter:junit-jupiter-engine)
BuildRequires: mvn(org.ow2.asm:asm)
BuildRequires: mvn(org.openjdk.nashorn:nashorn-core)

%description
H2 is a SQL database engine with a JDBC API, embedded and server modes,
in-memory and persistent databases, and a browser based console.

%package mvstore
Summary: Standalone H2 persistent key-value store
Group: Development/Java

%description mvstore
MVStore is H2's persistent map implementation for applications that use the
key-value API independently of the SQL database engine and JDBC driver.

%package javadoc
Summary: API documentation for H2 Database
Group: Development/Documentation

%description javadoc
API documentation for the H2 JDBC database engine.

%prep
%setup
%patch -p1
# ALT compendium exports the JDBC 1.0 DataSourceFactory API.
%pom_change_dep org.osgi:org.osgi.service.jdbc \
    org.osgi:osgi.cmpn:7.0.0 h2
# Build the Java 21 multi-release implementation from source.
find . -name '*.class' -delete
# The historical Lucene 6 port is superseded by upstream's Lucene 9 API.

%build
cd h2
# Java 21 is needed only for the MR implementation; base classes target 11.
%_jvmdir/java-21/bin/javac --release 21 \
    -d src/java21/precompiled src/java21/src/org/h2/util/Utils21.java
# Keep the JVM and SQL timezone names consistent in the upstream tests.
TZ=UTC %mvn_build

# Build the standalone publication with its own OSGi and JPMS identity.
mkdir -p bin ext temp
jts_version=$(sed -n 's/.*JTS_VERSION = "\([^"]*\)";.*/\1/p' src/tools/org/h2/build/Build.java)
test -n "$jts_version"
ln -sf "$(xmvn-resolve org.locationtech.jts:jts-core)" "ext/jts-core-$jts_version.jar"
%_jvmdir/java-21/bin/javac -sourcepath src/tools -d bin \
    src/tools/org/h2/build/*.java
%_jvmdir/java-21/bin/java -Dversion=11 -Xmx1g -cp bin:temp \
    org.h2.build.Build jarMVStore
sed 's/@version@/%version/g' src/installer/pom-mvstore-template.xml > target/h2-mvstore.pom

%install
cd h2
%mvn_package com.h2database:h2-mvstore mvstore
%mvn_artifact target/h2-mvstore.pom bin/h2-mvstore-%version.jar
%mvn_install

%files -f h2/.mfiles
%doc LICENSE.txt

%files mvstore -f h2/.mfiles-mvstore

%files javadoc -f h2/.mfiles-javadoc

%changelog
* Mon Nov 30 2026 Ivan Khanas <xeno@altlinux.org> 2.5.252-alt3
- Package the upstream standalone MVStore artifact.

* Thu Nov 19 2026 Ivan Khanas <xeno@altlinux.org> 2.5.252-alt2
- Fix FTBFS: Require the Servlet 5 compatibility API.

* Mon Nov 09 2026 Ivan Khanas <xeno@altlinux.org> 2.5.252-alt1
- New version.

* Tue Jun 18 2019 Igor Vlasenko <viy@altlinux.ru> 1.4.196-alt1_6jpp8
- fixed build with new jts

* Wed May 16 2018 Igor Vlasenko <viy@altlinux.ru> 1.4.196-alt1_3jpp8
- java update

* Wed Nov 22 2017 Igor Vlasenko <viy@altlinux.ru> 1.4.196-alt1_2jpp8
- new version

* Thu Nov 02 2017 Igor Vlasenko <viy@altlinux.ru> 1.4.192-alt1_2jpp8
- new version

* Tue Nov 22 2016 Igor Vlasenko <viy@altlinux.ru> 1.3.176-alt1_6jpp8
- new fc release

* Thu Feb 04 2016 Igor Vlasenko <viy@altlinux.ru> 1.3.176-alt1_4jpp8
- java 8 mass update

* Mon Sep 08 2014 Igor Vlasenko <viy@altlinux.ru> 1.3.168-alt1_4jpp7
- new release

* Mon Jul 28 2014 Igor Vlasenko <viy@altlinux.ru> 1.3.168-alt1_3jpp7
- new release

* Sun Sep 30 2012 Igor Vlasenko <viy@altlinux.ru> 1.3.168-alt1_2jpp7
- new version

* Sat Sep 29 2012 Igor Vlasenko <viy@altlinux.ru> 1.2.147-alt2_5jpp7
- fixed build

* Thu Sep 06 2012 Igor Vlasenko <viy@altlinux.ru> 1.2.147-alt1_5jpp7
- new version

