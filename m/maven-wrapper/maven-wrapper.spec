%define _unpackaged_files_terminate_build 1

Name: maven-wrapper
Version: 3.3.4
Release: alt1
Summary: Apache Maven Wrapper
License: Apache-2.0
Group: Development/Java
URL: https://maven.apache.org/tools/wrapper/
VCS: https://github.com/apache/maven-wrapper.git
Source: %name-%version.tar
BuildArch: noarch

BuildRequires(pre): rpm-macros-java
BuildRequires: java-21-openjdk-devel
BuildRequires: maven-local
BuildRequires: mvn(javax.inject:javax.inject)
BuildRequires: mvn(org.apache.maven:maven-core)
BuildRequires: mvn(org.apache.maven:maven-parent:pom:)
BuildRequires: mvn(org.apache.maven:maven-plugin-api)
BuildRequires: mvn(org.apache.maven:maven-settings)
BuildRequires: mvn(org.apache.maven.plugin-tools:maven-plugin-annotations)
BuildRequires: mvn(org.apache.maven.plugins:maven-assembly-plugin)
BuildRequires: mvn(org.apache.maven.plugins:maven-plugin-plugin)
BuildRequires: mvn(org.apache.maven.resolver:maven-resolver-api)
BuildRequires: mvn(org.apache.maven.shared:maven-shared-utils)
BuildRequires: mvn(org.codehaus.plexus:plexus-archiver)
BuildRequires: mvn(org.codehaus.plexus:plexus-io)
BuildRequires: mvn(org.hamcrest:hamcrest)
BuildRequires: mvn(org.junit.jupiter:junit-jupiter-api)
BuildRequires: mvn(org.mockito:mockito-core)

%description
The Maven Wrapper downloads and runs the Maven distribution selected by a
project in its wrapper configuration.

%package parent
Summary: Parent POM for Apache Maven Wrapper
Group: Development/Java

%description parent
The parent POM for the Apache Maven Wrapper modules.

%package distribution
Summary: Apache Maven Wrapper distribution archives
Group: Development/Java

%description distribution
The script, binary and source launcher templates used to add the Maven
Wrapper to a project.

%package plugin
Summary: Maven plugin for installing the Wrapper in a project
Group: Development/Java

%description plugin
The wrapper:wrapper goal installs the launcher scripts and writes the
Maven distribution settings in a project.

%javadoc_package

%prep
%setup
%pom_remove_plugin com.diffplug.spotless:spotless-maven-plugin
%pom_remove_plugin :maven-release-plugin
%mvn_package :maven-wrapper-parent parent
%mvn_package :maven-wrapper-distribution distribution
%mvn_package :maven-wrapper-plugin plugin

%build
%mvn_build -s

%install
%mvn_install

%files -f .mfiles-%name
%doc LICENSE NOTICE

%files parent -f .mfiles-parent

%files distribution -f .mfiles-distribution

%files plugin -f .mfiles-plugin

%changelog
* Tue Dec 01 2026 Ivan Khanas <xeno@altlinux.org> 3.3.4-alt1
- Initial build for Sisyphus.
