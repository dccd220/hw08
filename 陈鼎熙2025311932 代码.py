import pybullet as p
import pybullet_data
import time

# 1. 初始化仿真环境
p.connect(p.GUI)
p.setAdditionalSearchPath(pybullet_data.getDataPath())
p.setGravity(0, 0, -9.8)
plane_id = p.loadURDF("plane.urdf")
robot_id = p.loadURDF("franka_panda/panda.urdf", useFixedBase=1)

# 2. 加载物体
obj_id = p.loadURDF("cube.urdf", basePosition=[0.5, 0.0, 0.1], globalScaling=0.08)
# 目标放置点
target_pos = [0.5, -0.2, 0.1]

# 3. 逆运动学移动函数
def move_to(goal_pos):
    for _ in range(240):
        joint_poses = p.calculateInverseKinematics(robot_id, 11, goal_pos)
        for i in range(7):
            p.setJointMotorControl2(robot_id, i, p.POSITION_CONTROL, targetPosition=joint_poses[i])
        p.stepSimulation()
        time.sleep(1/240)

# 4. 夹爪控制
def control_gripper(open_flag):
    pos = 0.04 if open_flag else 0.0
    p.setJointMotorControl2(robot_id, 9, p.POSITION_CONTROL, targetPosition=pos, force=200)
    p.setJointMotorControl2(robot_id, 10, p.POSITION_CONTROL, targetPosition=pos, force=200)
    for _ in range(120):
        p.stepSimulation()
        time.sleep(1/240)

# 5. 执行流程
# 移动到物体上方
move_to([0.5, 0.0, 0.2])
# 下降
move_to([0.5, 0.0, 0.12])
# 抓取
control_gripper(False)
# 抬升
move_to([0.5, 0.0, 0.3])
# 搬运
move_to([0.5, -0.2, 0.3])
# 下降放置
move_to([0.5, -0.2, 0.12])
# 释放
control_gripper(True)
# 复位
move_to([0.5, -0.2, 0.3])

time.sleep(2)
p.disconnect()