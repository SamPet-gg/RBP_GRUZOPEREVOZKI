
import builtins
from service.json_service import JSONService
from viewmodel.route_viewmodel import RouteViewModel
from viewmodel.driver_viewmodel import DriverViewModel
from viewmodel.work_done_viewmodel import WorkDoneViewModel
from view.main_window import MainWindow

def main():
    # Сервис и ViewModel
    json_service = JSONService()
    route_vm = RouteViewModel(json_service)
    driver_vm = DriverViewModel(json_service)
    work_done_vm = WorkDoneViewModel(route_vm, driver_vm, json_service)

    # Глобальные переменные
    builtins.route_vm = route_vm
    builtins.work_done_vm = work_done_vm

    # Запуск
    app = MainWindow(route_vm, driver_vm, work_done_vm)
    app.mainloop()

if __name__ == "__main__":
    main()