%define _unpackaged_files_terminate_build 1

Name: jetbrains-python-imports-ranking-model
Version: 6
Release: alt1

Summary: Model for ranking Python imports in JetBrains IDEs
License: Apache-2.0
Group: Development/Java
URL: https://www.jetbrains.com/pycharm/

Source: %name-%version.tar

BuildRequires: java-21-openjdk-devel
BuildRequires: javapackages-local
BuildRequires: mvn(org.jetbrains:annotations)
BuildRequires: mvn(org.jetbrains.kotlin:kotlin-stdlib)

BuildArch: noarch

%description
CatBoost model data and its Java resource loader for ranking Python imports.

%prep
%setup

%build
mkdir -p build/classes
javac --release 17 -cp "$(xmvn-resolve org.jetbrains:annotations)" \
    -d build/classes \
    src/main/java/com/jetbrains/ml/models/PythonImportsRankingModelHolder.java
jar --create --file %name.jar -C build/classes . -C src/main/resources .

%install
%mvn_artifact pom.xml %name.jar
%mvn_install

%files -f .mfiles

%changelog
* Sat Nov 28 2026 Ivan Khanas <xeno@altlinux.org> 6-alt1
- Initial build for ALT.
