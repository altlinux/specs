%define _unpackaged_files_terminate_build 1

Name: jini
Version: 0.6.14
Release: alt1

Summary: Java INI reader, writer, schema, configuration and integrations
License: Apache-2.0
Group: Development/Java
URL: https://github.com/sshtools/jini
VCS: https://github.com/sshtools/jini.git

Source0: %name-%version.tar

BuildArch: noarch

BuildRequires(pre): rpm-macros-java
BuildRequires: java-17-openjdk-devel
BuildRequires: maven-local
BuildRequires: mvn(org.junit.jupiter:junit-jupiter-api)
BuildRequires: mvn(org.junit.jupiter:junit-jupiter-engine)
BuildRequires: mvn(org.apache.maven.plugin-tools:maven-plugin-annotations)
BuildRequires: mvn(org.apache.maven.plugins:maven-plugin-plugin)
BuildRequires: mvn(org.apache.maven:maven-plugin-api)
BuildRequires: mvn(org.apache.maven:maven-core)
BuildRequires: mvn(org.apache.maven:maven-model)

%description
Jini is a Java library for reading and writing INI files. The full upstream
project also provides Preferences, schema, configuration and serialization
modules, plus a Maven plugin for generating default INI files from schemas.

%package prefs
Summary: Java Preferences implementation backed by Jini
Group: Development/Java

%description prefs
A Java Preferences API implementation using Jini INI files as its backing store.

%package schema
Summary: Schema API and tools for Jini
Group: Development/Java

%description schema
Schema support for describing INI documents and generating default values.

%package config
Summary: Configuration framework based on Jini
Group: Development/Java

%description config
An INI configuration framework with schema support and change monitoring.

%package serialization
Summary: Java object serialization using Jini INI files
Group: Development/Java

%description serialization
Serialization and deserialization of Java objects using INI documents.

%package maven-plugin
Summary: Maven plugin for generating default INI files
Group: Development/Java

%description maven-plugin
A Maven plugin for generating default INI files from Jini schemas.

%package javadoc
Summary: API documentation for Jini
Group: Development/Java

%description javadoc
API documentation for the Jini libraries and Maven plugin.

%prep
%setup -q
# Do not publish source-classifier JARs; keep source files and run upstream tests.
%pom_remove_plugin org.apache.maven.plugins:maven-source-plugin
# Developer-local property files and coverage reports are not build inputs.
%pom_remove_plugin org.codehaus.mojo:properties-maven-plugin
%pom_remove_plugin org.jacoco:jacoco-maven-plugin
# Use the Maven plugin tooling version packaged in current Sisyphus.
%pom_add_plugin org.apache.maven.plugins:maven-plugin-plugin:3.9.0 maven-plugin

%mvn_package :jini-lib %name
%mvn_package :jini-prefs prefs
%mvn_package :jini-schema schema
%mvn_package :jini-config config
# Keep the upstream Maven artifact spelling while using a readable RPM name.
%mvn_package :jini-serialzation serialization
%mvn_package :jini-maven-plugin maven-plugin

%build
# XMvn's aggregate Javadoc misidentifies this mixed JPMS/nonmodular reactor.
# Run the normal reactor/tests, then document explicit sources in classpath mode.
%mvn_build -s -j
mkdir -p target
find lib/src/main/java prefs/src/main/java schema/src/main/java \
    config/src/main/java serialization/src/main/java maven-plugin/src/main/java \
    -type f -name '*.java' ! -name module-info.java | LC_ALL=C sort > target/javadoc-sources
%javadoc -quiet -Xdoclint:none -notimestamp -encoding UTF-8 -docencoding UTF-8 \
    --release 11 \
    -classpath "$(build-classpath maven/maven-core maven/maven-plugin-api maven/maven-model maven-plugin-tools/maven-plugin-annotations)" \
    -d target/site/apidocs @target/javadoc-sources

%install
%mvn_install

%files -f .mfiles-%name
%doc LICENSE

%files prefs -f .mfiles-prefs

%files schema -f .mfiles-schema

%files config -f .mfiles-config

%files serialization -f .mfiles-serialization

%files maven-plugin -f .mfiles-maven-plugin

%files javadoc -f .mfiles-javadoc

%changelog
* Fri Nov 13 2026 Ivan Khanas <xeno@altlinux.org> 0.6.14-alt1
- Initial build for ALT Linux.
