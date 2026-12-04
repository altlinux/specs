%define _unpackaged_files_terminate_build 1

Name: sqlite-jdbc
Version: 3.54.1.0
Release: alt1

Summary: SQLite JDBC library with system SQLite JNI support
License: Apache-2.0 AND BSD-2-Clause AND ISC
Group: Development/Java
URL: https://github.com/xerial/sqlite-jdbc
VCS: https://github.com/xerial/sqlite-jdbc.git

Source: %name-%version.tar
Patch: %name-%version-alt.patch

BuildRequires(pre): rpm-macros-java
BuildRequires: maven-local
BuildRequires: java-21-openjdk-devel
BuildRequires: gcc
BuildRequires: libsqlite3-devel
BuildRequires: mvn(org.slf4j:slf4j-api)
BuildRequires: mvn(org.graalvm.sdk:nativeimage)
BuildRequires: mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires: mvn(org.apache.maven.plugins:maven-enforcer-plugin)
BuildRequires: mvn(org.junit:junit-bom:pom:)
BuildRequires: mvn(org.junit.jupiter:junit-jupiter)
BuildRequires: mvn(org.assertj:assertj-core)
BuildRequires: mvn(org.junit-pioneer:junit-pioneer)
BuildRequires: mvn(org.mockito:mockito-core)
BuildRequires: mvn(com.tngtech.archunit:archunit-junit5)
BuildRequires: mvn(ch.qos.logback:logback-classic)

%description
SQLite JDBC driver. The JNI binding is built from source against the
system SQLite library. The upstream Graal native-image integration
sources are retained and compiled with the SDK API.

%package javadoc
Summary: API documentation for SQLite JDBC
Group: Development/Documentation
BuildArch: noarch

%description javadoc
API documentation for the SQLite JDBC driver.

%prep
%setup
%autopatch -p1
# Preserve both copyright notices and the shared ISC license text.
{
    sed -n '2s/^ \* //p' src/main/java/org/sqlite/Collation.java
    sed -n '2,/^ \*\//{
        /^ \*\//d
        s/^ \* \{0,1\}//
        s/[[:blank:]]*$//
        p
    }' src/main/java/org/sqlite/core/NativeDB.c
} > LICENSE.isc
# Build the JNI library from source; do not ship bundled foreign binaries.
find src/main/resources/org/sqlite/native -type f \
    \( -name '*.so' -o -name '*.dll' -o -name '*.dylib' \
    -o -name '*.jnilib' \) -delete
%pom_remove_plugin com.diffplug.spotless:spotless-maven-plugin
%pom_remove_plugin org.sonatype.central:central-publishing-maven-plugin
%mvn_file :sqlite-jdbc %name/%name

%build
# Generate the JNI headers before building the native test runtime.
xmvn --offline compile
cp target/jni-headers/org_sqlite_core_NativeDB.h target/jni-headers/NativeDB.h
gcc %optflags -fPIC -shared \
    -Itarget/jni-headers \
    -I%_jvmdir/java-21-openjdk/include \
    -I%_jvmdir/java-21-openjdk/include/linux \
    src/main/java/org/sqlite/core/NativeDB.c -lsqlite3 \
    -o target/libsqlitejdbc.so
%mvn_build -s -- -Dorg.sqlite.lib.path="$PWD/target"

%install
%mvn_install
install -Dpm755 target/libsqlitejdbc.so \
    %buildroot%_libdir/libsqlitejdbc.so

%files -f .mfiles-%name
%doc LICENSE LICENSE.zentus LICENSE.isc NOTICE
%_libdir/libsqlitejdbc.so

%files javadoc -f .mfiles-javadoc

%changelog
* Mon Nov 09 2026 Ivan Khanas <xeno@altlinux.org> 3.54.1.0-alt1
- New version.

* Tue Aug 16 2022 Igor Vlasenko <viy@altlinux.org> 3.15.1-alt1_8jpp11
- jdk17 support

* Sun May 26 2019 Igor Vlasenko <viy@altlinux.ru> 3.15.1-alt1_8jpp8
- new version

* Mon Apr 16 2018 Igor Vlasenko <viy@altlinux.ru> 3.15.1-alt1_6jpp8
- java update

* Sat Nov 04 2017 Igor Vlasenko <viy@altlinux.ru> 3.15.1-alt1_5jpp8
- new version

* Fri Dec 16 2016 Igor Vlasenko <viy@altlinux.ru> 3.8.11.2-alt1_4jpp8
- new fc release

* Sat Feb 13 2016 Igor Vlasenko <viy@altlinux.ru> 3.8.11.2-alt1_3jpp8
- new version

