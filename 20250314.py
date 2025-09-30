import cv2

# 列出所有可用的跟踪器
trackers = {
    'CSRT': 'TrackerCSRT_create',
    'KCF': 'TrackerKCF_create',
    'MOSSE': 'TrackerMOSSE_create',
    'MIL': 'TrackerMIL_create',
    'Boosting': 'TrackerBoosting_create',
    'MedianFlow': 'TrackerMedianFlow_create',
    'TLD': 'TrackerTLD_create',
    'GOTURN': 'TrackerGOTURN_create',
    'DaSiamRPN': 'TrackerDaSiamRPN_create'
}

print("可用的跟踪器:")
for name, func_name in trackers.items():
    try:
        # 首先尝试从cv2主模块获取
        create_func = getattr(cv2, func_name)
        create_func()
        print(f"- {name} (cv2) 可用")
    except AttributeError:
        try:
            # 尝试从legacy模块获取
            legacy_func = getattr(cv2.legacy, func_name)
            legacy_func()
            print(f"- {name} (legacy) 可用")
        except AttributeError:
            print(f"- {name} 不可用")
        except Exception as e:
            print(f"- {name} 创建失败: {str(e)}")
    except Exception as e:
        print(f"- {name} 创建失败: {str(e)}")



        # git add .
        # git commit -m "描述"
        # git pull origin  dev
        # git push origin dev