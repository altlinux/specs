%define _unpackaged_files_terminate_build 1
%define model_group org.jetbrains.intellij.deps.searchEverywhere.model

Name: intellij-deps-search-everywhere-models
Version: 252.0.1
Release: alt1

Summary: Search Everywhere inference models for IntelliJ-based IDEs
License: Apache-2.0
Group: Development/Java
URL: https://packages.jetbrains.team/maven/p/ij/intellij-dependencies/org/jetbrains/intellij/deps/searchEverywhere/model/

Source: %name-%version.tar

BuildRequires(pre): rpm-macros-java
BuildRequires: java-21-openjdk-devel
BuildRequires: javapackages-local

BuildArch: noarch

%description
Search Everywhere ranking models used by IntelliJ IDEA and PyCharm.
Both the standard and experimental model variants retain their upstream
Maven coordinates.

%prep
%setup

%build
model=find-action-model-252.0.0
find "$model/src" -type f -name '*.java' | LC_ALL=C sort > sources
javac --release 17 -d "$model/resources" @sources

for model in find-*-model-*/; do
    model=$(basename "$model")
    jar --create --date=1980-02-01T00:00:00Z \
        --file "$model.jar" -C "$model/resources" .
done

%install
# Keep separately published variants as independently resolvable versions.
%mvn_compat_version %model_group::::252.0.0 252.0.0
%mvn_compat_version %model_group::::252.0.1 252.0.1
for model in find-*-model-*/; do
    model=$(basename "$model")
    %mvn_artifact "$model/pom.xml" "$model.jar"
done
%mvn_install

%files -f .mfiles
%doc LICENSE.txt

%changelog
* Sun Nov 15 2026 Ivan Khanas <xeno@altlinux.org> 252.0.1-alt1
- Initial build for ALT.
