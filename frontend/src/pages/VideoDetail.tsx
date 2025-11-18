import { useEffect } from 'react';
import { useParams, Link } from 'react-router-dom';
import { useVideo } from '../hooks/useVideos';
import {
  ArrowLeftIcon,
  ArrowDownTrayIcon,
  ShareIcon,
  ClockIcon,
  CheckCircleIcon,
  ExclamationCircleIcon,
} from '@heroicons/react/24/outline';

export default function VideoDetail() {
  const { id } = useParams<{ id: string }>();
  const { video, loading, fetchVideo } = useVideo(Number(id));

  // Poll for status updates when generating
  useEffect(() => {
    if (video?.status === 'generating' || video?.status === 'processing') {
      const interval = setInterval(() => {
        fetchVideo();
      }, 5000);
      return () => clearInterval(interval);
    }
  }, [video?.status]);

  if (loading) {
    return (
      <div className="flex justify-center py-12">
        <div className="animate-spin rounded-full h-8 w-8 border-b-2 border-primary-600"></div>
      </div>
    );
  }

  if (!video) {
    return (
      <div className="text-center py-12">
        <p className="text-gray-500">Video not found</p>
        <Link to="/dashboard" className="text-primary-600 hover:underline mt-2 inline-block">
          Back to Dashboard
        </Link>
      </div>
    );
  }

  const getStatusDisplay = () => {
    switch (video.status) {
      case 'completed':
        return (
          <div className="flex items-center space-x-2 text-green-600">
            <CheckCircleIcon className="h-5 w-5" />
            <span>Completed</span>
          </div>
        );
      case 'processing':
      case 'generating':
        return (
          <div className="flex items-center space-x-2 text-yellow-600">
            <ClockIcon className="h-5 w-5 animate-spin" />
            <span>Generating video...</span>
          </div>
        );
      case 'failed':
        return (
          <div className="flex items-center space-x-2 text-red-600">
            <ExclamationCircleIcon className="h-5 w-5" />
            <span>Failed: {video.error_message}</span>
          </div>
        );
      default:
        return (
          <div className="flex items-center space-x-2 text-gray-600">
            <ClockIcon className="h-5 w-5" />
            <span>Draft</span>
          </div>
        );
    }
  };

  return (
    <div>
      {/* Header */}
      <div className="flex items-center justify-between mb-6">
        <div className="flex items-center space-x-4">
          <Link
            to="/dashboard"
            className="p-2 text-gray-500 hover:text-gray-700 rounded-lg hover:bg-gray-100"
          >
            <ArrowLeftIcon className="h-5 w-5" />
          </Link>
          <div>
            <h1 className="text-2xl font-bold text-gray-900">{video.title}</h1>
            <p className="text-gray-500">{video.description}</p>
          </div>
        </div>
        {getStatusDisplay()}
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
        {/* Video preview */}
        <div className="lg:col-span-2">
          <div className="card">
            {video.video_url ? (
              <video
                src={video.video_url}
                controls
                className="w-full rounded-lg"
                poster={video.thumbnail_url}
              />
            ) : (
              <div className="aspect-video bg-gray-100 rounded-lg flex items-center justify-center">
                {video.status === 'generating' || video.status === 'processing' ? (
                  <div className="text-center">
                    <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-primary-600 mx-auto mb-4"></div>
                    <p className="text-gray-500">Generating your video...</p>
                    <p className="text-sm text-gray-400 mt-1">This may take a few minutes</p>
                  </div>
                ) : (
                  <p className="text-gray-500">Video not yet generated</p>
                )}
              </div>
            )}

            {/* Actions */}
            {video.video_url && (
              <div className="flex space-x-3 mt-4">
                <a
                  href={video.video_url}
                  download
                  className="btn-primary flex items-center space-x-2"
                >
                  <ArrowDownTrayIcon className="h-5 w-5" />
                  <span>Download</span>
                </a>
                <button className="btn-secondary flex items-center space-x-2">
                  <ShareIcon className="h-5 w-5" />
                  <span>Share</span>
                </button>
              </div>
            )}
          </div>
        </div>

        {/* Video details */}
        <div className="space-y-4">
          <div className="card">
            <h3 className="font-semibold text-gray-900 mb-3">Video Details</h3>
            <dl className="space-y-2 text-sm">
              <div className="flex justify-between">
                <dt className="text-gray-500">Duration</dt>
                <dd className="font-medium">{video.duration_seconds}s</dd>
              </div>
              <div className="flex justify-between">
                <dt className="text-gray-500">Style</dt>
                <dd className="font-medium capitalize">{video.style}</dd>
              </div>
              <div className="flex justify-between">
                <dt className="text-gray-500">Format</dt>
                <dd className="font-medium capitalize">{video.format}</dd>
              </div>
              <div className="flex justify-between">
                <dt className="text-gray-500">Language</dt>
                <dd className="font-medium">{video.script_language === 'en' ? 'English' : 'Urdu'}</dd>
              </div>
              {video.cost_pkr && (
                <div className="flex justify-between">
                  <dt className="text-gray-500">Cost</dt>
                  <dd className="font-medium">PKR {video.cost_pkr.toLocaleString()}</dd>
                </div>
              )}
              <div className="flex justify-between">
                <dt className="text-gray-500">Created</dt>
                <dd className="font-medium">
                  {new Date(video.created_at).toLocaleDateString()}
                </dd>
              </div>
            </dl>
          </div>

          {video.script_text && (
            <div className="card">
              <h3 className="font-semibold text-gray-900 mb-3">Script</h3>
              <p className="text-sm text-gray-600 whitespace-pre-wrap">
                {video.script_text}
              </p>
            </div>
          )}
        </div>
      </div>
    </div>
  );
}
