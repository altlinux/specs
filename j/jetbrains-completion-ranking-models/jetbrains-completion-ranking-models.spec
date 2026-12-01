%define _unpackaged_files_terminate_build 1
%define model_group org.jetbrains.intellij.deps.completion

Name: jetbrains-completion-ranking-models
Version: 2026.3.0.1
Release: alt1

Summary: Completion ranking model data for JetBrains IDEs
License: Unknown
Group: Development/Java
URL: https://github.com/JetBrains/intellij-community
Source: %name-%version.tar

BuildArch: noarch

BuildRequires(pre): rpm-macros-java
BuildRequires: java-21-openjdk-devel
BuildRequires: javapackages-local
BuildRequires: mvn(org.jetbrains.kotlin:kotlin-stdlib)

%description
Published model data and feature definitions for IDE completion ranking.

%prep
%setup

%build
for model in completion-ranking-*/; do
    model=${model%/}
    jar --create --no-manifest --date=1980-02-01T00:00:00Z \
        --file "$model.jar" -C "$model/resources" .
done

%install
# Runtime variants use different resource paths and must coexist.
%mvn_compat_version %model_group:completion-ranking-java:::0.8.2 0.8.2
%mvn_compat_version %model_group:completion-ranking-java:::0.9.2 0.9.2
%mvn_compat_version %model_group:completion-ranking-kotlin:::0.4.1 0.4.1
%mvn_compat_version %model_group:completion-ranking-sh:::0.0.1 0.0.1
%mvn_compat_version %model_group:completion-ranking-sh:::0.0.2 0.0.2
for model in completion-ranking-*/; do
    model=${model%/}
    %mvn_artifact "$model/pom.xml" "$model.jar"
done
%mvn_install

%files -f .mfiles

%changelog
* Mon Nov 30 2026 Ivan Khanas <xeno@altlinux.org> 2026.3.0.1-alt1
- Initial build for ALT.
