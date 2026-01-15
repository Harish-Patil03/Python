
import psutil

def processDisplay():
    try :
        listprocess = []

        for proc in psutil.process_iter():
            pinfo = proc.as_dict(attrs=["pid","name","username"])
            pinfo["virtual_memory_usage"] = proc.memory_info().vms/(1024*1024)

            listprocess.append(pinfo)
    except (psutil.NoSuchProcess,psutil.AccessDenied,psutil.ZombieProcess):
        pass

    return listprocess


def main():
    print("-------Process Log With Memory Usage --------")

    processes = processDisplay()

    for elem in processes:
        print(elem)
    

if __name__ == "__main__":
    main()

