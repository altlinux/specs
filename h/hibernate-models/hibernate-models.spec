%define _unpackaged_files_terminate_build 1

Name: hibernate-models
Version: 1.3.5
Release: alt1

Summary: Common model for Java classes and annotations
License: Apache-2.0
Group: Development/Java
URL: https://github.com/hibernate/hibernate-models
VCS: https://github.com/hibernate/hibernate-models.git
BuildArch: noarch

Source: %name-%version.tar
Patch0: hibernate-models-offline-gradle.patch

BuildRequires(pre): rpm-macros-gradle
BuildRequires: java-21-openjdk-devel
BuildRequires: xgradle
BuildRequires: mvn(io.smallrye:jandex)
BuildRequires: mvn(jakarta.annotation:jakarta.annotation-api)
BuildRequires: mvn(jakarta.persistence:jakarta.persistence-api)
BuildRequires: mvn(net.bytebuddy:byte-buddy)
BuildRequires: mvn(org.apache.logging.log4j:log4j-core)
BuildRequires: mvn(org.assertj:assertj-core)
BuildRequires: mvn(org.jboss.logging:jboss-logging)
BuildRequires: mvn(org.junit.jupiter:junit-jupiter-api)
BuildRequires: mvn(org.junit.jupiter:junit-jupiter-engine)
BuildRequires: mvn(org.junit.jupiter:junit-jupiter-params)
BuildRequires: mvn(org.junit.platform:junit-platform-launcher)

%description
Hibernate Models represents Java classes, members and annotations from
reflection or metadata. This package provides the model and reflection support.

%package bytebuddy
Summary: Byte Buddy metadata support for Hibernate Models
Group: Development/Java

%description bytebuddy
Read class and annotation metadata through Byte Buddy TypePool.

%package jandex
Summary: Jandex metadata support for Hibernate Models
Group: Development/Java

%description jandex
Read class and annotation metadata from a Jandex index.

%package javadoc
Summary: API documentation for Hibernate Models
Group: Development/Java

%description javadoc
API documentation for Hibernate Models and its Byte Buddy and Jandex providers.

%prep
%setup
%autopatch -p1

%build
%gradle_publish

%install
%mvn_package :hibernate-models-bytebuddy bytebuddy
%mvn_package :hibernate-models-jandex jandex
%gradle_register --artifacts=hibernate-models
%gradle_register_javadoc --artifacts=hibernate-models
%gradle_install

%check
%gradle_check

%files -f .mfiles
%doc LICENSE

%files bytebuddy -f .mfiles-bytebuddy

%files jandex -f .mfiles-jandex

%files javadoc -f .mfiles-javadoc

%changelog
* Tue Nov 24 2026 Ivan Khanas <xeno@altlinux.org> 1.3.5-alt1
- Initial build for Sisyphus.
