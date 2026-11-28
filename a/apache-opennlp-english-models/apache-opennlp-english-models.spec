%define _unpackaged_files_terminate_build 1

Name: apache-opennlp-english-models
Version: 1.5
Release: alt1

Summary: English tokenizer, part-of-speech and chunking data for Apache OpenNLP
License: Apache-2.0
Group: Development/Java
URL: https://sourceforge.net/projects/opennlp/files/models-1.5/
Source: %name-%version.tar
Source1: LICENSE
BuildArch: noarch

BuildRequires(pre): rpm-macros-java
BuildRequires: java-21-openjdk-devel
BuildRequires: javapackages-local

%description
Pretrained model data for the English tokenizer, part-of-speech tagger
and phrase chunker in Apache OpenNLP.

%prep
%setup
install -pm644 %SOURCE1 LICENSE
%pom_remove_parent chunk
%pom_remove_parent postag
%pom_remove_parent tokenize

%build
for module in chunk postag tokenize; do
    jar --create --no-manifest --file "$module.jar" -C "$module" \
        "$(basename "$module"/*.bin)"
done

%install
for module in chunk postag tokenize; do
    %mvn_artifact "$module/pom.xml" "$module.jar"
done
%mvn_install

%files -f .mfiles
%doc LICENSE

%changelog
* Fri Nov 27 2026 Ivan Khanas <xeno@altlinux.org> 1.5-alt1
- Initial build for ALT.
