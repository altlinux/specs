%define _unpackaged_files_terminate_build 1
%define java_name cucumber-expressions

Name: cucumber-expressions-java
Version: 20.2.0
Release: alt1

Summary: Expression matching for Cucumber step definitions
License: MIT
Group: Development/Java
URL: https://github.com/cucumber/cucumber-expressions
VCS: https://github.com/cucumber/cucumber-expressions.git

Source0: %name-%version.tar
Source1: %name-%version-testdata.tar
Source2: LICENSE
Patch0: cucumber-expressions-system-java.patch

BuildArch: noarch

BuildRequires(pre): rpm-macros-java
BuildRequires: java-21-openjdk-devel
BuildRequires: maven-local
BuildRequires: mvn(biz.aQute.bnd:bnd-maven-plugin)
BuildRequires: mvn(com.fasterxml.jackson.core:jackson-databind)
BuildRequires: mvn(com.fasterxml.jackson.datatype:jackson-datatype-jdk8)
BuildRequires: mvn(com.fasterxml.jackson:jackson-bom:pom:)
BuildRequires: mvn(com.google.errorprone:error_prone_core)
BuildRequires: mvn(io.cucumber:cucumber-parent:pom:)
BuildRequires: mvn(org.apache.maven.plugins:maven-jar-plugin)
BuildRequires: mvn(org.apiguardian:apiguardian-api)
BuildRequires: mvn(org.assertj:assertj-bom:pom:)
BuildRequires: mvn(org.assertj:assertj-core)
BuildRequires: mvn(org.hamcrest:hamcrest)
BuildRequires: mvn(org.jacoco:jacoco-maven-plugin)
BuildRequires: mvn(org.jspecify:jspecify)
BuildRequires: mvn(org.junit.jupiter:junit-jupiter)
BuildRequires: mvn(org.junit:junit-bom:pom:)
BuildRequires: mvn(org.yaml:snakeyaml)

%description
Cucumber Expressions match Gherkin steps with Java step definitions and
convert captured arguments to their declared parameter types.

%package -n %java_name
Summary: Expression matching for Cucumber step definitions
Group: Development/Java

%description -n %java_name
Cucumber Expressions match Gherkin steps with Java step definitions and
convert captured arguments to their declared parameter types.

%package -n %{java_name}-javadoc
Summary: API documentation for Cucumber Expressions
Group: Development/Documentation

%description -n %{java_name}-javadoc
API documentation for the Cucumber Expressions Java library.

%prep
%setup -q -c -a 1
install -pm0644 %SOURCE2 LICENSE
%patch0 -p1
%pom_set_parent io.cucumber:cucumber-parent:5.8.0 java
%pom_remove_plugin org.apache.maven.plugins:maven-checkstyle-plugin java
%pom_xpath_set \
    "pom:dependencyManagement/pom:dependencies/pom:dependency[pom:groupId='org.junit' and pom:artifactId='junit-bom']/pom:version" \
    5.14.4 java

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
* Sun Nov 29 2026 Ivan Khanas <xeno@altlinux.org> 20.2.0-alt1
- Initial build for ALT.
