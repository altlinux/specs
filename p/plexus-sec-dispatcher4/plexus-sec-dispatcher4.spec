%define _unpackaged_files_terminate_build 1

Name: plexus-sec-dispatcher4
Version: 4.3.0
Release: alt1

Summary: Plexus security dispatcher for Maven 4
License: Apache-2.0
Group: Development/Java
URL: https://codehaus-plexus.github.io/plexus-sec-dispatcher/
VCS: https://github.com/codehaus-plexus/plexus-sec-dispatcher
BuildArch: noarch

Source0: %name-%version.tar
Source1: LICENSE-2.0.txt

BuildRequires(pre): rpm-macros-java
BuildRequires: maven-local
BuildRequires: java-17-openjdk-devel
BuildRequires: mvn(javax.inject:javax.inject)
BuildRequires: mvn(org.apache.maven.plugins:maven-jar-plugin)
BuildRequires: mvn(org.apache.maven.plugins:maven-surefire-plugin)
BuildRequires: mvn(org.apache.maven.surefire:surefire-junit-platform)
BuildRequires: mvn(org.codehaus.modello:modello-maven-plugin)
BuildRequires: mvn(org.codehaus.plexus:plexus:pom:)
BuildRequires: mvn(org.eclipse.sisu:sisu-maven-plugin)
BuildRequires: mvn(org.junit.jupiter:junit-jupiter)
BuildRequires: mvn(org.slf4j:slf4j-api:2)

%description
Plexus SecDispatcher encrypts and decrypts Maven 4 settings using
dispatchers and configurable master key sources.

%prep
%setup -q
cp -p %SOURCE1 LICENSE-2.0.txt
# The tests do not require a logging backend.
%pom_remove_dep org.slf4j:slf4j-simple
%pom_xpath_set pom:properties/pom:version.slf4j 2
%mvn_file :plexus-sec-dispatcher plexus-sec-dispatcher4/plexus-sec-dispatcher
%mvn_compat_version :plexus-sec-dispatcher %version

%build
%mvn_build -j

%install
%mvn_install

%files -f .mfiles
%doc LICENSE-2.0.txt

%changelog
* Tue Dec 01 2026 Ivan Khanas <xeno@altlinux.org> 4.3.0-alt1
- Initial build for ALT.
