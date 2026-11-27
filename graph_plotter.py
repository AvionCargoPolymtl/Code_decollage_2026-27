import matplotlib.pyplot as plt

def graph_plotter(array_vitesse,trainee_config1,trainee_config2,trainee_config3,poussee_moteur):
    fig,axe=plt.subplots()
    axe.plot(array_vitesse,trainee_config1,label="Configuration 1 : 1 banana")
    axe.plot(array_vitesse,trainee_config2,label="Configuration 2 : 2 flying pig")
    axe.plot(array_vitesse,trainee_config3,label="Configuration 3 : 3 waffles")
    axe.plot(array_vitesse,poussee_moteur,label="Engine thrust")
    axe.set_xlabel("Velocity")
    axe.set_ylabel("Total drag / engine thrust")
    axe.legend()
    fig.show()


