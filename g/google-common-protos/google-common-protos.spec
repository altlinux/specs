%define _unpackaged_files_terminate_build 1

Name: google-common-protos
Version: 2.82.0
Release: alt1
Summary: Google common protocol buffer classes for Java
License: Apache-2.0
Group: Development/Java
URL: https://github.com/googleapis/google-cloud-java/tree/main/java-common-protos
VCS: https://github.com/googleapis/google-cloud-java

Source0: google-common-protos-%version.tar
Patch0: google-common-protos-alt.patch

BuildArch: noarch
BuildRequires(pre): rpm-macros-java
BuildRequires: java-21-openjdk-devel
BuildRequires: maven-local
BuildRequires: mvn(org.apache.maven.plugins:maven-compiler-plugin) = 3.14.0
BuildRequires: mvn(org.apache.maven.plugins:maven-surefire-plugin) = 3.5.6
BuildRequires: mvn(com.google.protobuf:protobuf-java)

%description
Java classes generated from Google's common protocol buffer definitions,
including API messages and their associated gRPC service bindings.

%prep
%setup -q
%patch0 -p1
%mvn_package :google-common-protos-parent google-common-protos
%mvn_package :proto-google-common-protos google-common-protos
%pom_remove_plugin org.codehaus.mojo:flatten-maven-plugin proto-google-common-protos

%build
%mvn_build -s -- -f pom.xml -pl proto-google-common-protos -am

%install
%mvn_install

%files -f .mfiles-google-common-protos
%doc proto-google-common-protos/LICENSE

%package javadoc
Summary: API documentation for Google common protos
Group: Development/Java

%description javadoc
API documentation for the Google common protocol buffer classes.

%files javadoc -f .mfiles-javadoc

%changelog
* Fri Nov 13 2026 Ivan Khanas <xeno@altlinux.org> 2.82.0-alt1
- Initial package for ALT Linux
