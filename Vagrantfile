Vagrant.configure("2") do |config|

  # use ubuntu 20.04
  config.vm.box = "ubuntu/focal64"
  config.vm.hostname = "xmlrpc-server"

  # private network for client to reach server
  config.vm.network "private_network",
   ip: "192.168.56.10", 
   virtualbox__hostonlyadapter: "VirtualBox Host-Only Ethernet Adapter"


  # sync server folder to vm
  config.vm.synced_folder "./server", "/home/vagrant/Server"

  # run ansible 
  config.vm.provision "ansible_local" do |ansible|
    ansible.playbook = "playbook.yml"
  end

end
