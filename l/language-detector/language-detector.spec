%define _unpackaged_files_terminate_build 1

Name: language-detector
Version: 0.6
Release: alt1

Summary: Java library for detecting the language of text
License: Apache-2.0
Group: Development/Java
URL: https://github.com/optimaize/language-detector
VCS: https://github.com/optimaize/language-detector

Source: %name-%version.tar
Patch0: 0001-Use-current-Java-dependencies.patch

BuildRequires(pre): rpm-macros-java
BuildRequires: java-21-openjdk-devel
BuildRequires: maven-local
BuildRequires: mvn(com.google.guava:guava)
BuildRequires: mvn(org.jetbrains:annotations)
BuildRequires: mvn(org.slf4j:slf4j-api)
BuildRequires: mvn(ch.qos.logback:logback-classic)
BuildRequires: mvn(junit:junit)
BuildRequires: mvn(org.hamcrest:hamcrest-core)
BuildRequires: mvn(org.hamcrest:hamcrest-library)
BuildRequires: mvn(org.mockito:mockito-core)
BuildRequires: mvn(org.testng:testng)
BuildRequires: mvn(org.apache.maven.surefire:surefire-junit4)
BuildRequires: mvn(org.apache.maven.surefire:surefire-testng)

BuildArch: noarch

%description
Detect the language of text in Java using character n-gram profiles.
The library includes upstream language profiles for regular and short text.

%prep
%setup
%autopatch -p1
%pom_remove_plugin :maven-source-plugin
%pom_remove_plugin :maven-javadoc-plugin

%build
%mvn_build -j

%install
%mvn_install

%files -f .mfiles
%doc LICENSE

%changelog
* Fri Nov 27 2026 Ivan Khanas <xeno@altlinux.org> 0.6-alt1
- Initial build for ALT.
