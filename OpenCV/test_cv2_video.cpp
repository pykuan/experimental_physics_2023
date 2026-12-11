#include <opencv2/opencv.hpp>
#include <iostream>
#include <fstream>

struct TrackingConfig {
    cv::Scalar lower_liquid = cv::Scalar(0, 0, 0);
    cv::Scalar upper_liquid = cv::Scalar(179, 179, 100);
    cv::Scalar lower_label_1 = cv::Scalar(0, 110, 110);
    cv::Scalar upper_label_1 = cv::Scalar(10, 255, 255);
    cv::Scalar lower_label_2 = cv::Scalar(170, 110, 110);
    cv::Scalar upper_label_2 = cv::Scalar(179, 255, 255);
} config;

struct FrameResult {
    std::vector<double> time_array;
    std::vector<double> label_1x_array;
    std::vector<double> label_2x_array;
    std::vector<double> label_1y_array;
    std::vector<double> label_2y_array;
    std::vector<double> CM_x_array;
    std::vector<double> CM_y_array;
    std::vector<double> Im_array;
};

class Calculations {
    public:
        Calculations (FrameResult& result_) : result(result_) {}

        // Track labels
        void TrackLabels(cv::Mat& frame, std::vector<std::vector<cv::Point>>& contours_label) {
            int number_label = 0;
            std::vector<cv::Point2d> contours_label_CM;

            for (const auto& contour_label : contours_label) {
                double area_label = cv::contourArea(contour_label);
                if (area_label > 1000.) {

                    cv::polylines(frame, contour_label, true, cv::Scalar(0, 255, 0), 2);

                    double W = 0;
                    double X = 0;
                    double Y = 0;
                    #pragma omp parallel for collapse(2) reduction(+:W, X, Y)
                    for (int x = 0; x < frame.cols; x++) {
                        for (int y = 0; y < frame.rows; y++) {
                            if (cv::pointPolygonTest(contour_label, cv::Point(x, y), false) >= 0) {
                                double weight = 1;
                                W += weight;
                                X += weight * x;
                                Y += weight * y;
                            }
                        }
                    }
                    cv::Point2d contour_label_CM(X / W, Y / W);

                    int cx = static_cast<int>(contour_label_CM.x);
                    int cy = static_cast<int>(contour_label_CM.y);

                    frame(cv::Rect(cx, cy, 5, 5)).setTo(cv::Scalar(0, 255, 0));

                    contours_label_CM.push_back(contour_label_CM);
                    number_label++;
                }
            }

            if (number_label == 2) {
                contour_label_CM_1 = contours_label_CM[0];
                contour_label_CM_2 = contours_label_CM[1];
                LABEL_TRACKING_SUCCEED = true;
            }
        }


        // Track liquids
        void TrackLiquids(cv::Mat& frame, std::vector<std::vector<cv::Point>>& contours_liquid) {
            contour_liquid_CM = cv::Point2d(0., 0.);
            for (const auto& contour_liquid : contours_liquid) {
                double area_liquid = cv::contourArea(contour_liquid);
                if (area_liquid > 40000 && LABEL_TRACKING_SUCCEED) {
                    LIQUID_TRACKING_SUCCEED = true;
                    area_liquids += area_liquid;

                    cv::polylines(frame, contour_liquid, true, cv::Scalar(255, 0, 0), 2);

                    double W = 0;
                    double X = 0;
                    double Y = 0;
                    #pragma omp parallel for collapse(2) reduction(+:W, X, Y)
                    for (int x = 0; x < frame.cols; x++) {
                        for (int y = 0; y < frame.rows; y++) {
                            if (cv::pointPolygonTest(contour_liquid, cv::Point(x, y), false) >= 0) {
                                double weight = 1;
                                W += weight;
                                X += weight * x;
                                Y += weight * y;
                            }
                        }
                    }
                    contour_liquid_CM.x += X / W * area_liquid;
                    contour_liquid_CM.y += Y / W * area_liquid;
                }
            }
        }

        // Calculate the center of mass of the liquid
        void CenterOfMassLiquid(cv::Mat& frame, std::vector<std::vector<cv::Point>>& contours_liquid, double time) {
            if (LIQUID_TRACKING_SUCCEED) {
                contour_liquid_CM.x /= area_liquids;
                contour_liquid_CM.y /= area_liquids;

                int cx = static_cast<int>(contour_liquid_CM.x);
                int cy = static_cast<int>(contour_liquid_CM.y);

                frame(cv::Rect(cx, cy, 5, 5)).setTo(cv::Scalar(255, 0, 0));

                std::cout << "area: " << area_liquids << std::endl;
                std::cout << "center of mass: " << contour_liquid_CM << std::endl;
                double Ia = 0.;
                double Im = 0.;

                for (const auto& contour_liquid : contours_liquid) {
                    #pragma omp parallel for collapse(2) reduction(+:Ia)
                    for (int x = 0; x < frame.cols; x++) {
                        for (int y = 0; y < frame.rows; y++) {
                            if (cv::pointPolygonTest(contour_liquid, cv::Point(x, y), false) >= 0) {
                                double distance = std::abs((contour_label_CM_2.y - contour_label_CM_1.y) * x - (contour_label_CM_2.x - contour_label_CM_1.x) * y + contour_label_CM_2.x * contour_label_CM_1.y - contour_label_CM_2.y * contour_label_CM_1.x) / std::sqrt(std::pow(contour_label_CM_2.y - contour_label_CM_1.y, 2) + std::pow(contour_label_CM_2.x - contour_label_CM_1.x, 2));
                                double length = std::sqrt(std::pow(contour_label_CM_2.y - contour_label_CM_1.y, 2) + std::pow(contour_label_CM_2.x - contour_label_CM_1.x, 2));
                                double weight = distance / (4.5 / 20.5 * length);

                                Ia += (std::pow(x - contour_liquid_CM.x, 2) + std::pow(y - contour_liquid_CM.y, 2)) * weight;
                            }
                        }
                    }
                }
                Im = Ia; // Im += Ia / area_liquids * 127.2345; // 8cm高: 127.2345g
                std::cout << "moment of inertia: " << Im << std::endl; // should be 839.615

                result.time_array.push_back(time); // ms
                result.label_1x_array.push_back(contour_label_CM_1.x); // pixel
                result.label_2x_array.push_back(contour_label_CM_2.x); // pixel
                result.label_1y_array.push_back(contour_label_CM_1.y); // pixel
                result.label_2y_array.push_back(contour_label_CM_2.y); // pixel
                result.CM_x_array.push_back(contour_liquid_CM.x); // pixel
                result.CM_y_array.push_back(contour_liquid_CM.y); // pixel
                result.Im_array.push_back(Im); // pixel^4
            }
        }

        void Initialize() {
            LABEL_TRACKING_SUCCEED = false;
            contour_label_CM_1 = cv::Point2d(0., 0.);
            contour_label_CM_2 = cv::Point2d(0., 0.);

            LIQUID_TRACKING_SUCCEED = false;
            area_liquids = 0.;
            contour_liquid_CM = cv::Point2d(0., 0.);
        }

    private:
        FrameResult& result;

        bool LABEL_TRACKING_SUCCEED = false;
        cv::Point2d contour_label_CM_1 = cv::Point2d(0., 0.);
        cv::Point2d contour_label_CM_2 = cv::Point2d(0., 0.);

        bool LIQUID_TRACKING_SUCCEED = false;
        double area_liquids = 0.;
        cv::Point2d contour_liquid_CM = cv::Point2d(0., 0.);

};

int main() {

    cv::VideoCapture cap("testvideo_5.gif");

    int frame_width = static_cast<int>(cap.get(cv::CAP_PROP_FRAME_WIDTH));
    int frame_height = static_cast<int>(cap.get(cv::CAP_PROP_FRAME_HEIGHT));
    double frame_fps = static_cast<double>(cap.get(cv::CAP_PROP_FPS));

    int fourcc = cv::VideoWriter::fourcc('m', 'p', '4', 'v');
    cv::VideoWriter out("testvideo_output_5.mp4", fourcc, frame_fps, cv::Size(frame_width, frame_height));

    // bool LABEL_TRACKING_SUCCEED = false;
    // bool LIQUID_TRACKING_SUCCEED = false;

    FrameResult result;
    Calculations Calculation(result);

    while(cap.isOpened()) {
        cv::Mat frame;
        bool ret = cap.read(frame);
        if (!ret) {
            // std::cerr << "Error reading frame from video." << std::endl;
            break;
        }

        std::cout << "time: " << cap.get(cv::CAP_PROP_POS_MSEC) << " ms" << std::endl;
        std::cout << "frame number: " << cap.get(cv::CAP_PROP_POS_FRAMES) << std::endl;

        // Convert to HSV and back to BGR for color filtering
        cv::cvtColor(frame, frame, cv::COLOR_BGR2HSV);

        cv::Mat frame_colored_liquid;
        cv::inRange(frame, config.lower_liquid, config.upper_liquid, frame_colored_liquid);

        cv::Mat frame_colored_label_1, frame_colored_label_2, frame_colored_label;
        cv::inRange(frame, config.lower_label_1, config.upper_label_1, frame_colored_label_1);
        cv::inRange(frame, config.lower_label_2, config.upper_label_2, frame_colored_label_2);
        cv::bitwise_or(frame_colored_label_1, frame_colored_label_2, frame_colored_label);

        cv::Mat kernel = cv::getStructuringElement(cv::MORPH_RECT, cv::Size(15, 15));
        cv::dilate(frame_colored_liquid, frame_colored_liquid, kernel);
        cv::erode(frame_colored_liquid, frame_colored_liquid, kernel);

        std::vector<std::vector<cv::Point>> contours_liquid, contours_label;
        std::vector<cv::Vec4i> hierarchy_liquid, hierarchy_label;
        cv::findContours(frame_colored_liquid, contours_liquid, hierarchy_liquid, cv::RETR_EXTERNAL, cv::CHAIN_APPROX_SIMPLE);
        cv::findContours(frame_colored_label, contours_label, hierarchy_label, cv::RETR_EXTERNAL, cv::CHAIN_APPROX_SIMPLE);

        cv::cvtColor(frame, frame, cv::COLOR_HSV2BGR);

        // Track labels
        Calculation.TrackLabels(frame, contours_label);

        // Track liquids
        Calculation.TrackLiquids(frame, contours_liquid);

        // Calculate the center of mass of the liquid
        Calculation.CenterOfMassLiquid(frame, contours_liquid, cap.get(cv::CAP_PROP_POS_MSEC));

        cv::imshow("frame", frame);
        out.write(frame);

        std::cout << "-----" << std::endl;

        Calculation.Initialize();

        if ((cv::waitKey(1) & 0xFF) == 'q') {
            break;
        }


    }
    cap.release();
    out.release();
    cv::destroyAllWindows();

    std::ofstream output_file;
    output_file.open("testvideo_output_5.txt");
    for (size_t i = 0; i < result.time_array.size(); i++) {
        output_file << result.time_array[i] << " "
                    << result.label_1x_array[i] << " "
                    << result.label_2x_array[i] << " "
                    << result.label_1y_array[i] << " "
                    << result.label_2y_array[i] << " "
                    << result.CM_x_array[i] << " "
                    << result.CM_y_array[i] << " "
                    << result.Im_array[i] << std::endl;
    }
    output_file.close();

}
