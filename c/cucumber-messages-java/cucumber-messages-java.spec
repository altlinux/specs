%define _unpackaged_files_terminate_build 1
%define java_name cucumber-messages

Name: cucumber-messages-java
Version: 35.0.0
Release: alt1

Summary: Java message types and NDJSON streams for Cucumber
License: MIT
Group: Development/Java
URL: https://github.com/cucumber/messages
VCS: https://github.com/cucumber/messages.git

Source0: %name-%version.tar
Source1: %name-%version-testdata.tar
Source2: LICENSE
Patch0: cucumber-messages-system-java.patch

BuildArch: noarch

BuildRequires(pre): rpm-macros-java
BuildRequires: java-21-openjdk-devel
BuildRequires: maven-local
BuildRequires: mvn(biz.aQute.bnd:bnd-maven-plugin)
BuildRequires: mvn(com.google.errorprone:error_prone_core)
BuildRequires: mvn(io.cucumber:cucumber-parent:pom:)
BuildRequires: mvn(org.apache.maven.plugins:maven-jar-plugin)
BuildRequires: mvn(org.apiguardian:apiguardian-api)
BuildRequires: mvn(org.assertj:assertj-bom:pom:)
BuildRequires: mvn(org.assertj:assertj-core)
BuildRequires: mvn(org.codehaus.mojo:build-helper-maven-plugin)
BuildRequires: mvn(org.jacoco:jacoco-maven-plugin)
BuildRequires: mvn(org.jspecify:jspecify)
BuildRequires: mvn(org.junit.jupiter:junit-jupiter)
BuildRequires: mvn(org.junit:junit-bom:pom:)
BuildRequires: mvn(tools.jackson.core:jackson-databind)
BuildRequires: mvn(tools.jackson:jackson-bom:pom:)

%description
Cucumber Messages provides Java types based on the Cucumber message schema
and reads and writes message envelopes as newline-delimited JSON.

%package -n %java_name
Summary: Java message types and NDJSON streams for Cucumber
Group: Development/Java

%description -n %java_name
Cucumber Messages provides Java types based on the Cucumber message schema
and reads and writes message envelopes as newline-delimited JSON.

%package -n %{java_name}-javadoc
Summary: API documentation for Cucumber Messages
Group: Development/Documentation

%description -n %{java_name}-javadoc
API documentation for the Cucumber Messages Java library.

%prep
%setup -q -c -a 1
install -pm0644 %SOURCE2 LICENSE
%patch0 -p1
%pom_set_parent io.cucumber:cucumber-parent:5.8.0 java
%pom_remove_plugin org.apache.maven.plugins:maven-checkstyle-plugin java
%pom_xpath_set \
    "pom:dependencyManagement/pom:dependencies/pom:dependency[pom:groupId='org.junit' and pom:artifactId='junit-bom']/pom:version" \
    5.14.4 java
%pom_add_dep org.apiguardian:apiguardian-api:1.1.2:test java

cd java
%mvn_package : %java_name

%build
cd java
# Site and deploy are absent from the offline RPM lifecycle.
%mvn_build -- -Denforcer.skipRules=RequirePluginVersions

# Preserve the Java package paths while keeping the new SOURCE buildroot.
%define java_mvn_install() \
%global java_buildroot %{buildroot} \
%define name %{java_name} \
%define buildroot %{java_buildroot} \
%mvn_install

%install
cd java
%java_mvn_install

%files -n %java_name -f java/.mfiles-%java_name
%doc LICENSE

%files -n %{java_name}-javadoc -f java/.mfiles-javadoc

%changelog
* Sun Nov 29 2026 Ivan Khanas <xeno@altlinux.org> 35.0.0-alt1
- Initial build for ALT.
