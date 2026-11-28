Name:           count-files
Version:        1.0
Release:        1
Summary:        Script to count regular files in /etc
License:        Proprietary
BuildArch:      noarch
Source0:        count_files.sh

Requires:       bash
Requires:       findutils
Requires:       coreutils

%description
A Bash script that counts regular files in the /etc
directory, excluding directories and symbolic links.

%prep

%build

%install
mkdir -p %{buildroot}%{_bindir}
install -m 0755 %{SOURCE0} %{buildroot}%{_bindir}/count-files

%files
%{_bindir}/count-files
