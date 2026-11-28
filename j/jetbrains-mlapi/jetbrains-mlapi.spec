%define _unpackaged_files_terminate_build 1

Name: jetbrains-mlapi
Version: 0.2.4
Release: alt1

Summary: JetBrains machine learning model API
License: Apache-2.0
Group: Development/Java
URL: https://packages.jetbrains.team/maven/p/ij/intellij-dependencies/com/jetbrains/mlapi/

Source: %name-%version.tar
Patch0: 0001-Build-published-MLAPI-sources-with-Maven.patch
Patch1: 0002-Use-system-CatBoost-JVM-bindings.patch

# The adapter requires the native CatBoost JVM runtime.
ExcludeArch: %ix86

BuildRequires(pre): rpm-macros-java
BuildRequires: java-21-openjdk-devel
BuildRequires: maven-local
BuildRequires: mvn(ai.catboost:catboost-prediction)
BuildRequires: mvn(org.apache.maven.plugin-tools:maven-plugin-annotations)
BuildRequires: mvn(org.jetbrains.kotlin:kotlin-maven-plugin)
BuildRequires: mvn(org.jetbrains.kotlin:kotlin-maven-serialization)
BuildRequires: mvn(org.jetbrains.kotlin:kotlin-reflect)
BuildRequires: mvn(org.jetbrains.kotlin:kotlin-stdlib)
BuildRequires: mvn(org.jetbrains.kotlinx:kotlinx-serialization-core-jvm)
BuildRequires: mvn(org.jetbrains.kotlinx:kotlinx-serialization-json-jvm)
BuildRequires: mvn(org.slf4j:slf4j-api:2)

%description
JetBrains JVM libraries for loading and applying machine learning models.

%package core
Summary: Common JetBrains machine learning model API
Group: Development/Java
BuildArch: noarch

%description core
Model interfaces, feature preprocessing and inference bundle loading.

%package catboost
Summary: JetBrains machine learning API adapter for CatBoost
Group: Development/Java

%description catboost
Model bundle provider that uses the packaged CatBoost JVM runtime.

%package javadoc
Summary: API documentation for JetBrains MLAPI
Group: Development/Documentation
BuildArch: noarch

%description javadoc
Java API documentation for the CatBoost adapter.

%prep
%setup
%autopatch -p1

%build
%mvn_package :mlapi-core core
%mvn_package :mlapi-catboost catboost
%mvn_package :mlapi-reactor __noinstall
%mvn_build -s

%install
%mvn_install

%files core -f .mfiles-core
%doc LICENSE

%files catboost -f .mfiles-catboost

%files javadoc -f .mfiles-javadoc

%changelog
* Fri Nov 27 2026 Ivan Khanas <xeno@altlinux.org> 0.2.4-alt1
- Initial build for ALT.
